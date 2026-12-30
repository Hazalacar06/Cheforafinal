import json
import os
from pathlib import Path

from flask import Flask, jsonify, request, url_for
from werkzeug.exceptions import BadRequest

from db import close_db, get_db, init_db


RECIPE_FIELDS = {
    "name",
    "category",
    "ingredients",
    "instructions",
    "preparation_time",
    "servings",
}
REQUIRED_RECIPE_FIELDS = RECIPE_FIELDS - {"servings"}


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        DATABASE=str(Path(app.instance_path) / "chefora.sqlite3"),
    )
    if test_config is not None:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)
    app.teardown_appcontext(close_db)
    init_db(app)

    @app.errorhandler(404)
    def not_found(_error):
        return api_error("Kaynak bulunamadı.", 404)

    @app.errorhandler(405)
    def method_not_allowed(_error):
        return api_error("Bu HTTP metodu bu kaynak için desteklenmiyor.", 405)

    @app.get("/")
    def api_info():
        return jsonify(
            name="Chefora REST API",
            version="1.0.0",
            description=(
                "Yemek tariflerini oluşturma, listeleme, görüntüleme, "
                "güncelleme ve silme için JSON tabanlı REST API."
            ),
            endpoints=[
                {"method": "GET", "path": "/api/recipes"},
                {"method": "POST", "path": "/api/recipes"},
                {"method": "GET", "path": "/api/recipes/<id>"},
                {"method": "PUT", "path": "/api/recipes/<id>"},
                {"method": "PATCH", "path": "/api/recipes/<id>"},
                {"method": "DELETE", "path": "/api/recipes/<id>"},
            ],
        )

    @app.get("/api/recipes")
    def list_recipes():
        rows = get_db().execute(
            "SELECT * FROM recipes ORDER BY id DESC"
        ).fetchall()
        recipes = [_serialize_recipe(row) for row in rows]
        query = _normalize_search_text(request.args.get("q", "").strip())
        if query:
            recipes = [
                recipe
                for recipe in recipes
                if query in _normalize_search_text(recipe["name"])
            ]
        return jsonify(recipes)

    @app.post("/api/recipes")
    def create_recipe():
        payload = _read_json()
        if isinstance(payload, tuple):
            return payload
        error = _validate_recipe(payload)
        if error:
            return api_error(error, 400)

        db = get_db()
        cursor = db.execute(
            """
            INSERT INTO recipes
                (name, category, ingredients, instructions, preparation_time,
                 servings)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                payload["name"].strip(),
                payload["category"].strip(),
                json.dumps(payload["ingredients"], ensure_ascii=False),
                payload["instructions"].strip(),
                payload["preparation_time"],
                payload.get("servings", 1),
            ),
        )
        db.commit()
        recipe = db.execute(
            "SELECT * FROM recipes WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
        response = jsonify(recipe=_serialize_recipe(recipe))
        response.status_code = 201
        response.headers["Location"] = url_for(
            "get_recipe", recipe_id=cursor.lastrowid
        )
        return response

    @app.get("/api/recipes/<int:recipe_id>")
    def get_recipe(recipe_id):
        recipe = _find_recipe(recipe_id)
        if recipe is None:
            return api_error("Tarif bulunamadı.", 404)
        return jsonify(recipe=_serialize_recipe(recipe))

    @app.route("/api/recipes/<int:recipe_id>", methods=["PUT", "PATCH"])
    def update_recipe(recipe_id):
        existing = _find_recipe(recipe_id)
        if existing is None:
            return api_error("Tarif bulunamadı.", 404)

        payload = _read_json()
        if isinstance(payload, tuple):
            return payload
        if not isinstance(payload, dict):
            return api_error("İstek gövdesi bir JSON nesnesi olmalıdır.", 400)
        unknown_fields = set(payload) - RECIPE_FIELDS
        if unknown_fields:
            return api_error(
                f"Desteklenmeyen alan(lar): {', '.join(sorted(unknown_fields))}.",
                400,
            )
        if (
            request.method == "PUT"
            and not REQUIRED_RECIPE_FIELDS.issubset(payload)
        ):
            return api_error("PUT için tüm tarif alanları gönderilmelidir.", 400)
        if not payload:
            return api_error("Güncellenecek en az bir alan gönderilmelidir.", 400)

        serialized_existing = _serialize_recipe(existing)
        if request.method == "PUT":
            values = {
                field: payload[field] for field in REQUIRED_RECIPE_FIELDS
            }
            values["servings"] = payload.get("servings", 1)
        else:
            values = {
                field: serialized_existing[field] for field in RECIPE_FIELDS
            }
            values.update(payload)
        error = _validate_recipe(values)
        if error:
            return api_error(error, 400)

        db = get_db()
        db.execute(
            """
            UPDATE recipes
            SET name = ?, category = ?, ingredients = ?, instructions = ?,
                preparation_time = ?, servings = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (
                values["name"].strip(),
                values["category"].strip(),
                json.dumps(values["ingredients"], ensure_ascii=False),
                values["instructions"].strip(),
                values["preparation_time"],
                values["servings"],
                recipe_id,
            ),
        )
        db.commit()
        updated = _find_recipe(recipe_id)
        return jsonify(recipe=_serialize_recipe(updated))

    @app.delete("/api/recipes/<int:recipe_id>")
    def delete_recipe(recipe_id):
        db = get_db()
        cursor = db.execute("DELETE FROM recipes WHERE id = ?", (recipe_id,))
        if cursor.rowcount == 0:
            return api_error("Tarif bulunamadı.", 404)
        db.commit()
        return "", 204

    return app


def _read_json():
    if not request.is_json:
        return api_error("İstek gövdesi JSON (Content-Type: application/json) olmalıdır.", 400)
    try:
        payload = request.get_json()
    except BadRequest:
        return api_error("Geçerli bir JSON gövdesi gönderilmelidir.", 400)
    return payload


def _validate_recipe(payload):
    if not isinstance(payload, dict):
        return "İstek gövdesi bir JSON nesnesi olmalıdır."

    unknown_fields = set(payload) - RECIPE_FIELDS
    if unknown_fields:
        return f"Desteklenmeyen alan(lar): {', '.join(sorted(unknown_fields))}."

    missing_fields = REQUIRED_RECIPE_FIELDS - set(payload)
    if missing_fields:
        return f"Eksik alan(lar): {', '.join(sorted(missing_fields))}."

    if not isinstance(payload["name"], str) or not payload["name"].strip():
        return "name boş olmayan bir metin olmalıdır."
    if len(payload["name"].strip()) > 150:
        return "name en fazla 150 karakter olabilir."
    if not isinstance(payload["category"], str) or not payload["category"].strip():
        return "category boş olmayan bir metin olmalıdır."
    if len(payload["category"].strip()) > 100:
        return "category en fazla 100 karakter olabilir."
    if (
        not isinstance(payload["ingredients"], list)
        or not payload["ingredients"]
        or any(
            not isinstance(item, str) or not item.strip()
            for item in payload["ingredients"]
        )
    ):
        return "ingredients, boş olmayan metinlerden oluşan bir liste olmalıdır."
    if (
        not isinstance(payload["instructions"], str)
        or not payload["instructions"].strip()
    ):
        return "instructions boş olmayan bir metin olmalıdır."
    if (
        isinstance(payload["preparation_time"], bool)
        or not isinstance(payload["preparation_time"], int)
        or payload["preparation_time"] < 0
    ):
        return "preparation_time sıfır veya daha büyük bir tam sayı olmalıdır."
    servings = payload.get("servings", 1)
    if isinstance(servings, bool) or not isinstance(servings, int) or servings < 1:
        return "servings en az 1 olan bir tam sayı olmalıdır."
    return None


def _find_recipe(recipe_id):
    return get_db().execute(
        "SELECT * FROM recipes WHERE id = ?", (recipe_id,)
    ).fetchone()


def _serialize_recipe(row):
    return {
        "id": row["id"],
        "name": row["name"],
        "category": row["category"],
        "ingredients": json.loads(row["ingredients"]),
        "instructions": row["instructions"],
        "preparation_time": row["preparation_time"],
        "servings": row["servings"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


def _normalize_search_text(value):
    return value.replace("I", "ı").replace("İ", "i").casefold()


def api_error(message, status_code):
    return jsonify(error={"message": message}), status_code


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
