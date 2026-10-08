from src.agents.question_router import route_question
from src.agents.sql_generator import generate_sql
from src.tools.sql_validator import validate_sql
from src.rag.retriever import search_documents
from src.analytics.answer_engine import generate_business_answer


# ---------------------------------------------------------
# TEST QUESTION ROUTER
# ---------------------------------------------------------

def test_question_router():

    assert route_question(
        "Which region has the highest sales?"
    ) == "sql"

    assert route_question(
        "What is the return policy?"
    ) == "rag"

    assert route_question(
        "Which region has the highest sales and what does the marketing policy recommend?"
    ) == "hybrid"

    assert route_question(
        "Tell me a joke."
    ) == "unknown"

    print("PASS: Question Router")


# ---------------------------------------------------------
# TEST SQL GENERATOR
# ---------------------------------------------------------

def test_sql_generator():

    sql = generate_sql(
        "Which region has the highest sales?"
    )

    assert sql is not None
    assert "SELECT" in sql.upper()

    print("PASS: SQL Generator")


# ---------------------------------------------------------
# TEST SQL VALIDATOR
# ---------------------------------------------------------

def test_sql_validator():

    safe_sql = """
    SELECT *
    FROM customers;
    """

    dangerous_sql = """
    DELETE FROM customers;
    """

    safe_result, _ = validate_sql(safe_sql)
    dangerous_result, _ = validate_sql(dangerous_sql)

    assert safe_result is True
    assert dangerous_result is False

    print("PASS: SQL Validator")


# ---------------------------------------------------------
# TEST RAG
# ---------------------------------------------------------

def test_rag():

    results = search_documents(
        "What is the return policy?"
    )

    assert results is not None
    assert len(results) > 0

    print("PASS: RAG Retrieval")


# ---------------------------------------------------------
# TEST BUSINESS ANSWER ENGINE
# ---------------------------------------------------------

def test_answer_engine():

    columns = ["total_revenue"]

    rows = [
        (125000.50,)
    ]

    result = generate_business_answer(
        "What is the total revenue?",
        columns,
        rows
    )

    assert result is not None
    assert "answer" in result
    assert "insight" in result
    assert "recommendation" in result

    print("PASS: Business Answer Engine")


# ---------------------------------------------------------
# RUN ALL TESTS
# ---------------------------------------------------------

if __name__ == "__main__":

    print()
    print("========================================")
    print("SHOPSPHERE FULL SYSTEM TEST")
    print("========================================")
    print()

    test_question_router()

    test_sql_generator()

    test_sql_validator()

    test_rag()

    test_answer_engine()

    print()
    print("========================================")
    print("ALL SYSTEM TESTS PASSED!")
    print("========================================")