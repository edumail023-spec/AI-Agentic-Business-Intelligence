from src.analytics.answer_engine import generate_business_answer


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


print("\nBUSINESS ANSWER")
print("----------------")
print(result["answer"])

print("\nINSIGHT")
print("----------------")
print(result["insight"])

print("\nRECOMMENDATION")
print("----------------")
print(result["recommendation"])