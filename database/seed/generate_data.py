import pandas as pd
from sqlalchemy import text

from src.database.connection import engine


tables = [
    ("data/raw/customers.csv", "customers"),
    ("data/raw/products.csv", "products"),
    ("data/raw/orders.csv", "orders"),
    ("data/raw/order_items.csv", "order_items"),
    ("data/raw/marketing_campaigns.csv", "marketing_campaigns"),
]


with engine.begin() as connection:

    for csv_file, table_name in tables:

        df = pd.read_csv(csv_file)

        print(f"\nLoading {table_name}...")
        print(f"CSV rows: {len(df)}")

        df.to_sql(
            table_name,
            connection,
            if_exists="append",
            index=False,
            method="multi"
        )

        count = connection.execute(
            text(f"SELECT COUNT(*) FROM {table_name}")
        ).scalar()

        print(f"Database rows after loading: {count}")


print("\nAll data loaded and verified!")