from src.agents.sql_generator import generate_sql
from src.tools.sql_validator import validate_sql
from src.rag.retriever import search_documents
from src.analytics.answer_engine import generate_business_answer


print("========================================")
print("SHOPSPHERE AI BI SYSTEM TESTS")
print("========================================")


# -----------------------------------------
# TEST 1: SQL Generation
# -----------------------------------------

question = "What is the total revenue?"

sql = generate_sql(question)

assert sql is not None, "SQL generation failed."

print("\nTEST 1: SQL Generation")
print("PASSED")


# -----------------------------------------
# TEST 2: SQL Validation
# -----------------------------------------

safe_query = """
SELECT COUNT(*) FROM orders;
"""

is_safe, message = validate_sql(safe_query)

assert is_safe is True, "Safe SQL was rejected."

print("TEST 2: SQL Validation")
print("PASSED")


# -----------------------------------------
# TEST 3: Dangerous SQL
# -----------------------------------------

dangerous_query = """
DELETE FROM customers;
"""

is_safe, message = validate_sql(dangerous_query)

assert is_safe is False, "Dangerous SQL was accepted."

print("TEST 3: Dangerous SQL Blocking")
print("PASSED")


# -----------------------------------------
# TEST 4: Business Answer Engine
# -----------------------------------------

question = "Which product category has the highest sales?"

columns = ["category", "total_sales"]

rows = [
    ("Electronics", 1250000)
]

result = generate_business_answer(
    question,
    columns,
    rows
)

assert result["answer"] is not None
assert result["insight"] is not None
assert result["recommendation"] is not None

print("TEST 4: Business Answer Engine")
print("PASSED")


# -----------------------------------------
# TEST 5: RAG Retrieval
# -----------------------------------------

question = "What is the return policy?"

results = search_documents(question)

assert len(results) > 0, "RAG failed to retrieve information."

print("TEST 5: RAG Retrieval")
print("PASSED")


# -----------------------------------------
# FINAL RESULT
# -----------------------------------------

print("\n========================================")
print("ALL TESTS PASSED SUCCESSFULLY!")
print("========================================")