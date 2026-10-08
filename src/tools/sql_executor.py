from sqlalchemy import text

from src.database.connection import engine


def execute_sql(sql_query):
    """
    Execute a read-only SQL query and return the results.
    """

    try:
        with engine.connect() as connection:
            result = connection.execute(text(sql_query))

            rows = result.fetchall()
            columns = result.keys()

            return columns, rows

    except Exception as error:
        print("SQL execution failed!")
        print(error)

        return None, None


if __name__ == "__main__":

    test_query = """
    SELECT
        p.category,
        SUM(oi.quantity * oi.unit_price) AS total_sales
    FROM products p
    JOIN order_items oi
        ON p.product_id = oi.product_id
    GROUP BY p.category
    ORDER BY total_sales DESC
    LIMIT 1;
    """

    columns, rows = execute_sql(test_query)

    if rows:
        print("Query executed successfully!")
        print("\nColumns:", list(columns))

        for row in rows:
            print("Result:", row)