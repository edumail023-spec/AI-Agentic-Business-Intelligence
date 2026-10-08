from pathlib import Path


def load_database_schema():
    schema_path = Path("database/schema/database_schema.txt")

    with open(schema_path, "r", encoding="utf-8") as file:
        schema = file.read()

    return schema


if __name__ == "__main__":
    schema = load_database_schema()

    print("Database schema loaded successfully!")
    print("\n--- DATABASE SCHEMA ---")
    print(schema)