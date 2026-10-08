from src.analytics.chart_engine import generate_chart


# Test 1: Category chart

question = "Show me sales by category"

columns = ["category", "total_sales"]

rows = [
    ("Electronics", 1250000),
    ("Fashion", 850000),
    ("Home", 620000),
    ("Books", 400000)
]


chart = generate_chart(
    question,
    columns,
    rows
)

print("\nChart file:")
print(chart)