def route_question(question):
    """
    Decide whether a user question should be handled by
    SQL, RAG, Hybrid processing, or marked as unknown.
    """

    question_lower = question.lower().strip()

    # ---------------------------------------------------------
    # Policy / document-related keywords
    # ---------------------------------------------------------
    policy_keywords = [
        "policy",
        "return",
        "refund",
        "marketing policy",
        "inventory policy",
        "customer policy",
        "business policy",
        "company policy",
        "shipping policy",
        "cancellation policy",
        "discount policy"
    ]

    # ---------------------------------------------------------
    # Database / business-data keywords
    # ---------------------------------------------------------
    data_keywords = [
        "sales",
        "revenue",
        "orders",
        "customers",
        "customer",
        "products",
        "product",
        "category",
        "region",
        "payment",
        "quantity",
        "average order",
        "aov",
        "profit",
        "date",
        "month",
        "year"
    ]

    has_policy_keyword = any(
        keyword in question_lower
        for keyword in policy_keywords
    )

    has_data_keyword = any(
        keyword in question_lower
        for keyword in data_keywords
    )

    # ---------------------------------------------------------
    # Hybrid question
    # ---------------------------------------------------------
    if has_policy_keyword and has_data_keyword:
        return "hybrid"

    # ---------------------------------------------------------
    # RAG question
    # ---------------------------------------------------------
    if has_policy_keyword:
        return "rag"

    # ---------------------------------------------------------
    # SQL question
    # ---------------------------------------------------------
    if has_data_keyword:
        return "sql"

    # ---------------------------------------------------------
    # Unknown question
    # ---------------------------------------------------------
    return "unknown"