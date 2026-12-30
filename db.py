import sqlite3

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    with app.app_context():
        db = get_db()
        with db:
            db.execute("BEGIN")
            with app.open_resource("schema.sql") as schema_file:
                db.execute(schema_file.read().decode("utf-8"))
            _migrate_legacy_recipe_schema(db, app)


def _migrate_legacy_recipe_schema(db, app):
    column_info = db.execute("PRAGMA table_info(recipes)").fetchall()
    columns = {row["name"] for row in column_info}
    servings_info = next(
        (row for row in column_info if row["name"] == "servings"),
        None,
    )
    servings_has_default = (
        servings_info is not None
        and str(servings_info["dflt_value"]).strip("()'\"") == "1"
    )
    requires_rebuild = (
        "title" in columns
        or "prep_time_minutes" in columns
        or (
            servings_info is not None
            and (not servings_info["notnull"] or not servings_has_default)
        )
    )

    if not requires_rebuild:
        if servings_info is None:
            db.execute(
                "ALTER TABLE recipes "
                "ADD COLUMN servings INTEGER NOT NULL DEFAULT 1 "
                "CHECK (servings >= 1)"
            )
        return

    db.execute("ALTER TABLE recipes RENAME TO recipes_legacy")
    with app.open_resource("schema.sql") as schema_file:
        db.execute(schema_file.read().decode("utf-8"))
    name_column = "title" if "title" in columns else "name"
    category_value = "category" if "category" in columns else "'Genel'"
    preparation_time_column = (
        "prep_time_minutes"
        if "prep_time_minutes" in columns
        else "preparation_time"
    )
    servings_value = "servings" if "servings" in columns else "1"
    created_at_value = "created_at" if "created_at" in columns else "CURRENT_TIMESTAMP"
    updated_at_value = "updated_at" if "updated_at" in columns else "CURRENT_TIMESTAMP"
    db.execute(
        f"""
        INSERT INTO recipes
            (id, name, category, ingredients, instructions, preparation_time,
             servings, created_at, updated_at)
        SELECT id, {name_column}, {category_value}, ingredients, instructions,
               {preparation_time_column}, {servings_value}, {created_at_value},
               {updated_at_value}
        FROM recipes_legacy
        """
    )
    db.execute("DROP TABLE recipes_legacy")
