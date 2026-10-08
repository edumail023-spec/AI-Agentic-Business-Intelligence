from src.database.connection import engine
from sqlalchemy import text

with engine.connect() as connection:

    print("DATABASE:")
    print(connection.execute(text("SELECT current_database();")).scalar())

    print("\nSCHEMA:")
    print(connection.execute(text("SELECT current_schema();")).scalar())

    print("\nCUSTOMERS:")
    print(connection.execute(text("SELECT COUNT(*) FROM customers;")).scalar())

    print("\nPRODUCTS:")
    print(connection.execute(text("SELECT COUNT(*) FROM products;")).scalar())

    print("\nORDERS:")
    print(connection.execute(text("SELECT COUNT(*) FROM orders;")).scalar())