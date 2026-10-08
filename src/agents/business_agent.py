from src.agents.sql_generator import generate_sql
from src.tools.sql_executor import execute_sql
from src.tools.sql_validator import validate_sql
from src.analytics.answer_engine import generate_business_answer
from src.analytics.chart_engine import generate_chart
from src.rag.retriever import search_documents

def needs_rag(question):

    question_lower = question.lower()

    rag_keywords = [
        "policy",
        "return",
        "refund",
        "marketing policy",
        "inventory policy",
        "customer policy",
        "business policy",
        "company policy"
    ]

    for keyword in rag_keywords:

        if keyword in question_lower:
            return True

    return False

def ask_business_question(question):

        # -----------------------------------------
    # RAG document question
    # -----------------------------------------

    if needs_rag(question):

        print("\nQuestion classified as: BUSINESS DOCUMENT")

        results = search_documents(question)

        print("\n================================")
        print("RELEVANT BUSINESS INFORMATION")
        print("================================")

        if not results:

            print("No relevant business policy information found.")

        else:

            for result in results[:3]:

                print(f"\nSource: {result['filename']}")
                print(f"Relevance Score: {result['score']}")
                print(f"Information: {result['content']}")

        return

    # Step 1: Generate SQL
    sql_query = generate_sql(question)

    if sql_query is None:
        print("\nI could not generate a SQL query for this question.")
        return

    print("\nGenerated SQL:")
    print(sql_query)

    # Step 2: Validate SQL
    is_safe, validation_message = validate_sql(sql_query)

    print("\nSQL Validation:")
    print(validation_message)

    if not is_safe:
        print("\nQuery blocked for security reasons.")
        return

    # Step 3: Execute SQL
    columns, rows = execute_sql(sql_query)

    if rows is None:
        print("\nUnable to execute SQL.")
        return

    # Step 4: Generate business answer
    result = generate_business_answer(
        question,
        columns,
        rows
    )

    # Step 5: Generate chart
    chart = generate_chart(
    question,
    columns,
    rows
    )

    # Step 5: Display business answer
    print("\n================================")
    print("BUSINESS ANSWER")
    print("================================")
    print(result["answer"])

    print("\n================================")
    print("BUSINESS INSIGHT")
    print("================================")
    print(result["insight"])

    print("\n================================")
    print("RECOMMENDATION")
    print("================================")
    print(result["recommendation"])

    if chart:
        print("\n================================")
        print("CHART")
        print("================================")
        print(f"Chart generated: {chart}")

if __name__ == "__main__":

    print("ShopSphere Business Intelligence Agent")
    print("--------------------------------------")

    question = input("\nAsk a business question: ")

    ask_business_question(question)