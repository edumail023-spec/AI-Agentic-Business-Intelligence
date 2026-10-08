from src.agents.question_router import route_question


def test_sql_question():
    result = route_question(
        "Which region has the highest sales?"
    )

    assert result == "sql"


def test_rag_question():
    result = route_question(
        "What is the return policy?"
    )

    assert result == "rag"


def test_hybrid_question():
    result = route_question(
        "Which region has the highest sales and what does the marketing policy recommend?"
    )

    assert result == "hybrid"


def test_unknown_question():
    result = route_question(
        "Tell me a joke."
    )

    assert result == "unknown"


if __name__ == "__main__":
    test_sql_question()
    test_rag_question()
    test_hybrid_question()
    test_unknown_question()

    print("Question Router Tests Passed!")