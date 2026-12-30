CREATE TABLE IF NOT EXISTS recipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 150),
    category TEXT NOT NULL CHECK (length(trim(category)) BETWEEN 1 AND 100),
    ingredients TEXT NOT NULL,
    instructions TEXT NOT NULL CHECK (length(trim(instructions)) > 0),
    preparation_time INTEGER NOT NULL CHECK (preparation_time >= 0),
    servings INTEGER NOT NULL DEFAULT 1 CHECK (servings >= 1),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
