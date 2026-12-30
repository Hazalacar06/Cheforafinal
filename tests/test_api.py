import sqlite3

import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    return create_app(
        {"TESTING": True, "DATABASE": str(tmp_path / "test.sqlite3")}
    )


@pytest.fixture
def client(app):
    with app.test_client() as test_client:
        yield test_client


def recipe_data(**overrides):
    data = {
        "name": "Mercimek çorbası",
        "category": "Çorba",
        "ingredients": ["1 su bardağı mercimek", "1 adet soğan"],
        "instructions": "Malzemeleri pişirin ve blenderdan geçirin.",
        "preparation_time": 35,
    }
    data.update(overrides)
    return data


def test_root_returns_api_metadata_as_json(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json
    metadata = response.get_json()
    assert metadata["name"] == "Chefora REST API"
    assert metadata["version"] == "1.0.0"
    assert metadata["description"]
    listed_methods = {endpoint["method"] for endpoint in metadata["endpoints"]}
    assert {"GET", "POST", "PUT", "DELETE"} <= listed_methods


def test_recipe_crud_lifecycle(client):
    created_response = client.post("/api/recipes", json=recipe_data())

    assert created_response.status_code == 201
    assert created_response.headers["Location"] == "/api/recipes/1"
    created = created_response.get_json()["recipe"]
    assert created["name"] == "Mercimek çorbası"
    assert created["category"] == "Çorba"
    assert created["preparation_time"] == 35
    assert created["servings"] == 1
    assert created["ingredients"] == ["1 su bardağı mercimek", "1 adet soğan"]
    assert created["id"] == 1

    list_response = client.get("/api/recipes")
    assert list_response.status_code == 200
    assert isinstance(list_response.get_json(), list)
    assert list_response.get_json()[0]["id"] == 1

    detail_response = client.get("/api/recipes/1")
    assert detail_response.status_code == 200
    assert detail_response.get_json()["recipe"]["name"] == "Mercimek çorbası"

    updated_response = client.patch(
        "/api/recipes/1", json={"category": "Ana yemek"}
    )
    assert updated_response.status_code == 200
    updated = updated_response.get_json()["recipe"]
    assert updated["category"] == "Ana yemek"
    assert updated["name"] == "Mercimek çorbası"

    deleted_response = client.delete("/api/recipes/1")
    assert deleted_response.status_code == 204
    assert client.get("/api/recipes/1").status_code == 404


def test_T1_empty_recipe_list_is_json_array(client):
    response = client.get("/api/recipes")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == []


def test_T2_valid_recipe_creation_returns_created_recipe(client):
    response = client.post("/api/recipes", json=recipe_data())

    assert response.status_code == 201
    assert response.is_json
    recipe = response.get_json()["recipe"]
    assert recipe["id"] == 1
    assert recipe["name"] == "Mercimek çorbası"
    assert recipe["category"] == "Çorba"


def test_T3_missing_required_recipe_field_returns_json_400(client):
    payload = recipe_data()
    del payload["name"]

    response = client.post("/api/recipes", json=payload)

    assert response.status_code == 400
    assert response.is_json
    assert "error" in response.get_json()


def test_T4_missing_recipe_returns_json_404(client):
    response = client.get("/api/recipes/9999")

    assert response.status_code == 404
    assert response.is_json


def test_T5_put_category_update_is_visible_in_get(client):
    created = client.post("/api/recipes", json=recipe_data()).get_json()["recipe"]

    updated = client.put(
        f"/api/recipes/{created['id']}",
        json=recipe_data(category="Ev yemeği"),
    )
    fetched = client.get(f"/api/recipes/{created['id']}")

    assert updated.status_code == 200
    assert fetched.status_code == 200
    assert fetched.get_json()["recipe"]["category"] == "Ev yemeği"


def test_T6_delete_returns_empty_204_then_get_returns_404(client):
    created = client.post("/api/recipes", json=recipe_data()).get_json()["recipe"]

    deleted = client.delete(f"/api/recipes/{created['id']}")
    fetched = client.get(f"/api/recipes/{created['id']}")

    assert deleted.status_code == 204
    assert deleted.data == b""
    assert fetched.status_code == 404


@pytest.mark.parametrize(
    ("query", "expected_names"),
    [
        ("mErCiMeK", ["Mercimek çorbası"]),
        ("ışık", ["Işık"]),
        ("IŞIK", ["Işık"]),
        ("istanbul", ["İstanbul"]),
        ("İSTANBUL", ["İstanbul"]),
        ("şık", ["Şık Tasarım", "Işık"]),
        ("DAĞ", ["Dağ Aracı"]),
    ],
)
def test_T7_recipe_name_search_is_case_insensitive(
    client, query, expected_names
):
    for name in (
        "Mercimek çorbası",
        "Işık",
        "İstanbul",
        "Şık Tasarım",
        "Dağ Aracı",
    ):
        response = client.post(
            "/api/recipes",
            json=recipe_data(name=name),
        )
        assert response.status_code == 201

    response = client.get("/api/recipes", query_string={"q": query})

    assert response.status_code == 200
    assert response.is_json
    assert [recipe["name"] for recipe in response.get_json()] == expected_names


def test_T8_recipe_persists_when_app_is_recreated(app, client):
    recipe = client.post("/api/recipes", json=recipe_data()).get_json()["recipe"]
    restarted_app = create_app(
        {"TESTING": True, "DATABASE": app.config["DATABASE"]}
    )

    with restarted_app.test_client() as restarted_client:
        response = restarted_client.get(f"/api/recipes/{recipe['id']}")

    assert response.status_code == 200
    assert response.get_json()["recipe"]["name"] == recipe["name"]


def test_T9_malformed_json_returns_json_400(client):
    response = client.post(
        "/api/recipes",
        data='{"name": ',
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.is_json
    assert "error" in response.get_json()


def test_T10_api_home_returns_name_and_endpoint_list_as_json(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json
    body = response.get_json()
    assert body["name"] == "Chefora REST API"
    assert body["endpoints"]
    assert any(
        endpoint["path"] == "/api/recipes"
        for endpoint in body["endpoints"]
    )


@pytest.mark.parametrize(
    "overrides",
    [
        {"name": ""},
        {"category": ""},
        {"ingredients": []},
        {"instructions": "  "},
        {"preparation_time": -1},
        {"preparation_time": True},
        {"preparation_time": 2.5},
    ],
)
def test_create_rejects_invalid_recipe_fields(client, overrides):
    response = client.post("/api/recipes", json=recipe_data(**overrides))

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_create_rejects_missing_field(client):
    payload = recipe_data()
    del payload["category"]

    response = client.post("/api/recipes", json=payload)

    assert response.status_code == 400
    assert "category" in response.get_json()["error"]["message"]


def test_put_requires_all_editable_fields(client):
    client.post("/api/recipes", json=recipe_data())

    response = client.put("/api/recipes/1", json={"name": "Yeni ad"})

    assert response.status_code == 400
    assert "tüm tarif alanları" in response.get_json()["error"]["message"]


def test_put_replaces_recipe_with_new_model_fields(client):
    client.post("/api/recipes", json=recipe_data())
    replacement = recipe_data(
        name="Sebze çorbası",
        category="Çorba",
        ingredients=["havuç", "patates"],
        preparation_time=25,
    )

    response = client.put("/api/recipes/1", json=replacement)

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json()["recipe"]["name"] == "Sebze çorbası"
    assert response.get_json()["recipe"]["category"] == "Çorba"
    assert response.get_json()["recipe"]["preparation_time"] == 25
    detail = client.get("/api/recipes/1")
    assert detail.status_code == 200
    assert detail.get_json()["recipe"]["ingredients"] == ["havuç", "patates"]


def test_create_accepts_custom_servings(client):
    response = client.post(
        "/api/recipes",
        json=recipe_data(servings=4),
    )

    assert response.status_code == 201
    assert response.is_json
    assert response.get_json()["recipe"]["servings"] == 4


def test_create_rejects_invalid_servings(client):
    for servings in (0, -1, True, 2.5):
        response = client.post(
            "/api/recipes",
            json=recipe_data(servings=servings),
        )

        assert response.status_code == 400


def test_missing_recipe_returns_json_404(client):
    response = client.get("/api/recipes/999")

    assert response.status_code == 404
    assert "error" in response.get_json()


def test_create_requires_json_content_type(client):
    response = client.post(
        "/api/recipes",
        data='{"name": "Mercimek çorbası"}',
        content_type="text/plain",
    )

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_legacy_database_schema_is_migrated(tmp_path):
    database = tmp_path / "legacy.sqlite3"
    with sqlite3.connect(database) as connection:
        connection.executescript(
            """
            CREATE TABLE recipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL CHECK (
                    length(trim(title)) BETWEEN 1 AND 150
                ),
                ingredients TEXT NOT NULL,
                instructions TEXT NOT NULL CHECK (length(trim(instructions)) > 0),
                prep_time_minutes INTEGER NOT NULL CHECK (prep_time_minutes >= 0),
                servings INTEGER NOT NULL CHECK (servings >= 1),
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            INSERT INTO recipes
                (title, ingredients, instructions, prep_time_minutes, servings)
            VALUES
                ('Mercimek çorbası', '["mercimek"]', 'Pişir.', 30, 4);
            """
        )

    app = create_app({"TESTING": True, "DATABASE": str(database)})

    with app.test_client() as client:
        response = client.get("/api/recipes/1")

    recipe = response.get_json()["recipe"]
    assert response.status_code == 200
    assert recipe["name"] == "Mercimek çorbası"
    assert recipe["category"] == "Genel"
    assert recipe["preparation_time"] == 30
    assert recipe["servings"] == 4


def test_migration_adds_default_to_existing_servings_column(tmp_path):
    database = tmp_path / "servings-without-default.sqlite3"
    with sqlite3.connect(database) as connection:
        connection.executescript(
            """
            CREATE TABLE recipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                ingredients TEXT NOT NULL,
                instructions TEXT NOT NULL,
                preparation_time INTEGER NOT NULL,
                servings INTEGER NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            INSERT INTO recipes
                (name, category, ingredients, instructions, preparation_time,
                 servings)
            VALUES ('Pancake', 'Kahvaltı', '["un"]', 'Karıştır.', 15, 3);
            """
        )

    app = create_app({"TESTING": True, "DATABASE": str(database)})

    with app.test_client() as client:
        existing = client.get("/api/recipes/1")
        created = client.post("/api/recipes", json=recipe_data())

    assert existing.status_code == 200
    assert existing.get_json()["recipe"]["servings"] == 3
    assert created.status_code == 201
    assert created.get_json()["recipe"]["servings"] == 1
