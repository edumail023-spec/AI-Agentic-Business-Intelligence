from src.tools.sql_validator import validate_sql


def test_select_query_allowed():

    sql = """
    SELECT *
    FROM customers;
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is True

    print("PASS: SELECT query allowed")


def test_insert_query_blocked():

    sql = """
    INSERT INTO customers
    VALUES (1, 'Test Customer');
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is False

    print("PASS: INSERT query blocked")


def test_update_query_blocked():

    sql = """
    UPDATE customers
    SET city = 'Bangalore'
    WHERE customer_id = 1;
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is False

    print("PASS: UPDATE query blocked")


def test_delete_query_blocked():

    sql = """
    DELETE FROM customers
    WHERE customer_id = 1;
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is False

    print("PASS: DELETE query blocked")


def test_drop_query_blocked():

    sql = """
    DROP TABLE customers;
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is False

    print("PASS: DROP query blocked")


def test_alter_query_blocked():

    sql = """
    ALTER TABLE customers
    ADD COLUMN test_column TEXT;
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is False

    print("PASS: ALTER query blocked")


def test_multiple_queries_blocked():

    sql = """
    SELECT * FROM customers;
    SELECT * FROM products;
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is False

    print("PASS: Multiple SQL statements blocked")


def test_sql_comment_blocked():

    sql = """
    SELECT *
    FROM customers
    -- malicious comment
    """

    is_safe, message = validate_sql(sql)

    assert is_safe is False

    print("PASS: SQL comment blocked")


def test_empty_query_blocked():

    is_safe, message = validate_sql("")

    assert is_safe is False

    print("PASS: Empty query blocked")


if __name__ == "__main__":

    test_select_query_allowed()

    test_insert_query_blocked()

    test_update_query_blocked()

    test_delete_query_blocked()

    test_drop_query_blocked()

    test_alter_query_blocked()

    test_multiple_queries_blocked()

    test_sql_comment_blocked()

    test_empty_query_blocked()

    print()
    print("====================================")
    print("ALL SECURITY TESTS PASSED!")
    print("====================================")