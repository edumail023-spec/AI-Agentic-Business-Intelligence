import re


FORBIDDEN_KEYWORDS = [
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "CREATE",
    "GRANT",
    "REVOKE",
    "EXECUTE",
    "CALL"
]


def validate_sql(sql_query):
    """
    Validate that the SQL query is read-only and contains
    only a single SELECT statement.
    """

    if not sql_query:
        return False, "SQL query is empty."

    query = sql_query.strip()

    # -----------------------------------------
    # Remove trailing semicolon
    # -----------------------------------------

    if query.endswith(";"):
        query = query[:-1].strip()

    # -----------------------------------------
    # Reject SQL comments
    # -----------------------------------------

    if "--" in query or "/*" in query or "*/" in query:
        return False, "SQL comments are not allowed."

    # -----------------------------------------
    # Only SELECT queries
    # -----------------------------------------

    if not query.upper().startswith("SELECT"):
        return False, "Only SELECT queries are allowed."

    # -----------------------------------------
    # Prevent multiple statements
    # -----------------------------------------

    if ";" in query:
        return False, "Multiple SQL statements are not allowed."

    # -----------------------------------------
    # Check dangerous keywords
    # -----------------------------------------

    query_upper = query.upper()

    for keyword in FORBIDDEN_KEYWORDS:

        if re.search(rf"\b{keyword}\b", query_upper):

            return False, (
                f"Forbidden SQL keyword detected: {keyword}"
            )

    return True, "SQL query is safe."


if __name__ == "__main__":

    test_queries = {

        "Safe SELECT": """
            SELECT COUNT(*) FROM orders
        """,

        "DELETE": """
            DELETE FROM customers
        """,

        "DROP": """
            DROP TABLE customers
        """,

        "Multiple statements": """
            SELECT * FROM orders;
            DELETE FROM orders
        """,

        "Comment": """
            SELECT * FROM orders -- dangerous comment
        """
    }

    for name, query in test_queries.items():

        is_safe, message = validate_sql(query)

        print("\nTest:", name)
        print("Safe:", is_safe)
        print("Message:", message)