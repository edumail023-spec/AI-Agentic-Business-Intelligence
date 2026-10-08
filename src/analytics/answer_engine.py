def generate_business_answer(question, columns, rows):

    question_lower = question.lower().strip()

    # ---------------------------------------------------------
    # Helper function
    # ---------------------------------------------------------
    def get_value(index=0):
        if rows and len(rows[0]) > index:
            return rows[0][index]
        return None

    # ---------------------------------------------------------
    # 1. TOTAL REVENUE
    # ---------------------------------------------------------
    if (
        "total revenue" in question_lower
        or "total sales" in question_lower
        or "overall revenue" in question_lower
        or "overall sales" in question_lower
    ):
        value = get_value()

        if value is not None:
            value = float(value)

            return {
                "answer": f"Total revenue is ₹{value:,.2f}.",
                "insight": "This represents the total revenue generated from delivered orders.",
                "recommendation": "Monitor revenue trends over time and identify the products and regions contributing the most revenue."
            }

    # ---------------------------------------------------------
    # 2. SALES FOR A DATE RANGE
    # ---------------------------------------------------------
    if (
        ("between" in question_lower or "from" in question_lower)
        and ("sales" in question_lower or "revenue" in question_lower)
    ):
        value = get_value()

        if value is not None:
            value = float(value)

            return {
                "answer": f"Revenue for the requested period is ₹{value:,.2f}.",
                "insight": "The result shows revenue generated during the selected date range.",
                "recommendation": "Compare this period with previous periods to identify growth or decline."
            }

    # ---------------------------------------------------------
    # 3. MONTH / YEAR SALES
    # ---------------------------------------------------------
    if (
        any(
            month in question_lower
            for month in [
                "january", "february", "march", "april",
                "may", "june", "july", "august",
                "september", "october", "november", "december"
            ]
        )
        and any(
            word in question_lower
            for word in ["sales", "revenue"]
        )
    ):
        value = get_value()

        if value is not None:
            value = float(value)

            return {
                "answer": f"Revenue for the requested period is ₹{value:,.2f}.",
                "insight": "This shows the revenue generated during the selected month.",
                "recommendation": "Compare this period with surrounding months to identify sales trends."
            }

    # ---------------------------------------------------------
    # 4. YEAR SALES
    # ---------------------------------------------------------
    if (
        any(
            word in question_lower
            for word in ["sales", "revenue"]
        )
        and any(char.isdigit() for char in question_lower)
    ):
        value = get_value()

        if value is not None and not isinstance(value, str):
            value = float(value)

            return {
                "answer": f"Revenue for the requested year is ₹{value:,.2f}.",
                "insight": "The result represents revenue generated during the selected year.",
                "recommendation": "Compare yearly revenue with previous years to evaluate business growth."
            }

    # ---------------------------------------------------------
    # 5. HIGHEST SALES CATEGORY
    # ---------------------------------------------------------
    if (
        "highest sales category" in question_lower
        or "best category" in question_lower
        or "category has the highest sales" in question_lower
        or "category performs best" in question_lower
    ):
        if rows:
            category = rows[0][0]
            sales = float(rows[0][1])

            return {
                "answer": f"{category} is the highest-selling category with revenue of ₹{sales:,.2f}.",
                "insight": f"The {category} category is currently the strongest-performing product category.",
                "recommendation": f"Consider increasing inventory and marketing support for the {category} category."
            }

    # ---------------------------------------------------------
    # 6. SALES BY CATEGORY
    # ---------------------------------------------------------
    if (
        "sales by category" in question_lower
        or "revenue by category" in question_lower
        or "category sales" in question_lower
    ):
        return {
            "answer": "Sales have been calculated for each product category.",
            "insight": "The category-level breakdown helps identify high- and low-performing categories.",
            "recommendation": "Focus inventory and marketing resources on categories with consistently strong sales."
        }

    # ---------------------------------------------------------
    # 7. TOP PRODUCTS
    # ---------------------------------------------------------
    if (
        "top products" in question_lower
        or "best selling products" in question_lower
        or "top 10 products" in question_lower
        or "best products" in question_lower
    ):
        if rows:
            top_product = rows[0][0]
            top_sales = float(rows[0][1])

            return {
                "answer": f"The top-selling product is {top_product} with revenue of ₹{top_sales:,.2f}.",
                "insight": "The top products are responsible for a significant portion of sales.",
                "recommendation": "Monitor inventory levels of top-selling products to reduce the risk of stock shortages."
            }

    # ---------------------------------------------------------
    # 8. SALES BY REGION
    # ---------------------------------------------------------
    if (
        "sales by region" in question_lower
        or "revenue by region" in question_lower
        or "region has the highest sales" in question_lower
        or "highest sales region" in question_lower
    ):
        if rows:
            top_region = rows[0][0]
            top_sales = float(rows[0][1])

            return {
                "answer": f"{top_region} has the highest sales with revenue of ₹{top_sales:,.2f}.",
                "insight": f"{top_region} is currently the strongest-performing sales region.",
                "recommendation": f"Consider providing additional inventory and marketing support to the {top_region} region."
            }

    # ---------------------------------------------------------
    # 9. CUSTOMERS BY CITY
    # ---------------------------------------------------------
    if (
        "customers by city" in question_lower
        or "customer count by city" in question_lower
        or "which city has the most customers" in question_lower
    ):
        if rows:
            city = rows[0][0]
            count = rows[0][1]

            return {
                "answer": f"{city} has the highest customer count with {count} customers.",
                "insight": "Customer concentration varies across cities.",
                "recommendation": "Use high-customer cities as priority markets for targeted campaigns."
            }

    # ---------------------------------------------------------
    # 10. CUSTOMERS BY REGION
    # ---------------------------------------------------------
    if (
        "customers by region" in question_lower
        or "which region has the most customers" in question_lower
        or "customer count by region" in question_lower
    ):
        if rows:
            region = rows[0][0]
            count = rows[0][1]

            return {
                "answer": f"{region} has the highest customer count with {count} customers.",
                "insight": "Customer distribution differs between regions.",
                "recommendation": "Prioritize customer engagement and marketing activities in regions with larger customer bases."
            }

    # ---------------------------------------------------------
    # 11. TOTAL CUSTOMERS
    # ---------------------------------------------------------
    if (
        "how many customers" in question_lower
        or "total customers" in question_lower
        or "number of customers" in question_lower
    ):
        count = get_value()

        if count is not None:
            return {
                "answer": f"There are {count} customers in the database.",
                "insight": "This represents the current customer base available in the ShopSphere database.",
                "recommendation": "Track customer growth and retention over time."
            }

    # ---------------------------------------------------------
    # 12. TOTAL ORDERS
    # ---------------------------------------------------------
    if (
        "total orders" in question_lower
        or "how many orders" in question_lower
        or "number of orders" in question_lower
    ):
        count = get_value()

        if count is not None:
            return {
                "answer": f"There are {count} orders in the database.",
                "insight": "The order count provides an overall view of transaction activity.",
                "recommendation": "Monitor order volume alongside revenue and average order value."
            }

    # ---------------------------------------------------------
    # 13. ORDER STATUS
    # ---------------------------------------------------------
    if (
        "orders by status" in question_lower
        or "order status" in question_lower
        or "cancelled orders" in question_lower
        or "delivered orders" in question_lower
        or "pending orders" in question_lower
    ):
        return {
            "answer": "The order status distribution has been calculated.",
            "insight": "Order status helps evaluate successful deliveries and potential operational issues.",
            "recommendation": "Monitor cancelled and pending orders to identify operational problems."
        }

    # ---------------------------------------------------------
    # 14. PAYMENT METHODS
    # ---------------------------------------------------------
    if (
        "sales by payment" in question_lower
        or "revenue by payment" in question_lower
        or "payment method" in question_lower
    ):
        if rows:
            payment = rows[0][0]
            sales = float(rows[0][1])

            return {
                "answer": f"{payment} generates the highest sales with ₹{sales:,.2f}.",
                "insight": f"{payment} is currently the strongest-performing payment method.",
                "recommendation": "Ensure this payment option remains reliable and convenient for customers."
            }

    # ---------------------------------------------------------
    # 15. TOTAL QUANTITY SOLD
    # ---------------------------------------------------------
    if (
        "total quantity sold" in question_lower
        or "how many products were sold" in question_lower
        or "quantity sold" in question_lower
    ):
        quantity = get_value()

        if quantity is not None:
            return {
                "answer": f"Total quantity sold is {quantity}.",
                "insight": "This represents the total number of product units sold through delivered orders.",
                "recommendation": "Use product-level quantity trends to improve inventory planning."
            }

    # ---------------------------------------------------------
    # 16. AVERAGE ORDER VALUE
    # ---------------------------------------------------------
    if (
        "average order value" in question_lower
        or "aov" in question_lower
        or "average order" in question_lower
    ):
        value = get_value()

        if value is not None:
            value = float(value)

            return {
                "answer": f"The average order value is ₹{value:,.2f}.",
                "insight": "Average order value indicates how much customers spend per completed order on average.",
                "recommendation": "Use bundles, cross-selling, and targeted offers to increase average order value."
            }

    # ---------------------------------------------------------
    # 17. MONTHLY SALES TREND
    # ---------------------------------------------------------
    if (
        "monthly sales" in question_lower
        or "monthly revenue" in question_lower
        or "sales by month" in question_lower
        or "revenue by month" in question_lower
    ):
        return {
            "answer": "Monthly sales have been calculated.",
            "insight": "The monthly trend helps identify periods of increasing or decreasing business performance.",
            "recommendation": "Investigate strong and weak months to improve future sales planning."
        }

    # ---------------------------------------------------------
    # 18. FALLBACK
    # ---------------------------------------------------------
    return {
        "answer": "The business analysis was completed.",
        "insight": "The available data was analyzed based on the requested question.",
        "recommendation": "Use the result and visualization to support business decision-making."
    }