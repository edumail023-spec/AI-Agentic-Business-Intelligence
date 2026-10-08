import re


def generate_sql(question):
    """
    Convert a natural-language business question
    into a safe, read-only SQL query.
    """

    question_lower = question.lower().strip()

    # ---------------------------------------------------------
    # 1. TOTAL REVENUE
    # ---------------------------------------------------------
    if (
        ("total revenue" in question_lower)
        or ("total sales" in question_lower)
        or ("overall revenue" in question_lower)
        or ("overall sales" in question_lower)
    ):
        return """
        SELECT
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_revenue
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered';
        """

    # ---------------------------------------------------------
    # 2. SALES BETWEEN TWO MONTHS
    # ---------------------------------------------------------
    date_range_match = re.search(
        r"(?:between|from)\s+"
        r"(january|february|march|april|may|june|july|august|"
        r"september|october|november|december)"
        r"\s+(20\d{2})"
        r"(?:\s+and|\s+to)\s+"
        r"(january|february|march|april|may|june|july|august|"
        r"september|october|november|december)"
        r"\s+(20\d{2})",
        question_lower
    )

    if date_range_match and any(
        word in question_lower
        for word in ["sales", "revenue"]
    ):
        start_month = date_range_match.group(1)
        start_year = date_range_match.group(2)
        end_month = date_range_match.group(3)
        end_year = date_range_match.group(4)

        month_numbers = {
            "january": 1,
            "february": 2,
            "march": 3,
            "april": 4,
            "may": 5,
            "june": 6,
            "july": 7,
            "august": 8,
            "september": 9,
            "october": 10,
            "november": 11,
            "december": 12
        }

        start_month_number = month_numbers[start_month]
        end_month_number = month_numbers[end_month]

        return f"""
        SELECT
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_revenue
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered'
          AND o.order_date >= '{start_year}-{start_month_number:02d}-01'
          AND o.order_date < (
              DATE '{end_year}-{end_month_number:02d}-01'
              + INTERVAL '1 month'
          );
        """

    # ---------------------------------------------------------
    # 3. SALES FOR SPECIFIC MONTH AND YEAR
    # ---------------------------------------------------------
    month_match = re.search(
        r"\b(january|february|march|april|may|june|july|august|"
        r"september|october|november|december)\s+(20\d{2})\b",
        question_lower
    )

    if month_match and any(
        word in question_lower
        for word in ["sales", "revenue"]
    ):
        month_name = month_match.group(1)
        year = month_match.group(2)

        month_numbers = {
            "january": 1,
            "february": 2,
            "march": 3,
            "april": 4,
            "may": 5,
            "june": 6,
            "july": 7,
            "august": 8,
            "september": 9,
            "october": 10,
            "november": 11,
            "december": 12
        }

        month = month_numbers[month_name]

        return f"""
        SELECT
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_revenue
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered'
          AND EXTRACT(YEAR FROM o.order_date) = {year}
          AND EXTRACT(MONTH FROM o.order_date) = {month};
        """

    # ---------------------------------------------------------
    # 4. SALES FOR SPECIFIC YEAR
    # ---------------------------------------------------------
    year_match = re.search(
        r"\b(20\d{2})\b",
        question_lower
    )

    if year_match and any(
        word in question_lower
        for word in ["sales", "revenue"]
    ):
        year = year_match.group(1)

        return f"""
        SELECT
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_revenue
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered'
          AND EXTRACT(YEAR FROM o.order_date) = {year};
        """

    # ---------------------------------------------------------
    # 5. HIGHEST SALES CATEGORY
    # ---------------------------------------------------------
    if (
        "highest sales category" in question_lower
        or "best category" in question_lower
        or "category has the highest sales" in question_lower
        or "category performs best" in question_lower
    ):
        return """
        SELECT
            p.category,
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_sales
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        JOIN products p
            ON oi.product_id = p.product_id
        WHERE o.order_status = 'Delivered'
        GROUP BY p.category
        ORDER BY total_sales DESC
        LIMIT 1;
        """

    # ---------------------------------------------------------
    # 6. TOP PRODUCTS
    # ---------------------------------------------------------
    if (
        "top products" in question_lower
        or "best selling products" in question_lower
        or "top 10 products" in question_lower
        or "best products" in question_lower
    ):
        return """
        SELECT
            p.product_name,
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_sales
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        JOIN products p
            ON oi.product_id = p.product_id
        WHERE o.order_status = 'Delivered'
        GROUP BY p.product_name
        ORDER BY total_sales DESC
        LIMIT 10;
        """

    # ---------------------------------------------------------
    # 7. SALES BY REGION
    # ---------------------------------------------------------
    if (
        "sales by region" in question_lower
        or "revenue by region" in question_lower
        or "region has the highest sales" in question_lower
        or "highest sales region" in question_lower
    ):
        return """
        SELECT
            o.region,
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_sales
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered'
        GROUP BY o.region
        ORDER BY total_sales DESC;
        """

    # ---------------------------------------------------------
    # 8. CUSTOMERS BY CITY
    # ---------------------------------------------------------
    if (
        "customers by city" in question_lower
        or "customer count by city" in question_lower
        or "which city has the most customers" in question_lower
        or "customers from" in question_lower
    ):
        city_match = re.search(
            r"(?:customers from|customers in)\s+([a-zA-Z ]+)",
            question_lower
        )

        if city_match:
            city = city_match.group(1).strip()

            return f"""
            SELECT
                city,
                COUNT(*) AS customer_count
            FROM customers
            WHERE LOWER(city) = LOWER('{city}')
            GROUP BY city;
            """

        return """
        SELECT
            city,
            COUNT(*) AS customer_count
        FROM customers
        GROUP BY city
        ORDER BY customer_count DESC;
        """

    # ---------------------------------------------------------
    # 9. CUSTOMERS BY REGION
    # ---------------------------------------------------------
    if (
        "customers by region" in question_lower
        or "which region has the most customers" in question_lower
        or "customer count by region" in question_lower
    ):
        return """
        SELECT
            region,
            COUNT(*) AS customer_count
        FROM customers
        GROUP BY region
        ORDER BY customer_count DESC;
        """

    # ---------------------------------------------------------
    # 10. TOTAL CUSTOMERS
    # ---------------------------------------------------------
    if (
        "how many customers" in question_lower
        or "total customers" in question_lower
        or "number of customers" in question_lower
    ):
        return """
        SELECT
            COUNT(*) AS total_customers
        FROM customers;
        """

    # ---------------------------------------------------------
    # 11. TOTAL ORDERS
    # ---------------------------------------------------------
    if (
        "total orders" in question_lower
        or "how many orders" in question_lower
        or "number of orders" in question_lower
    ):
        return """
        SELECT
            COUNT(*) AS total_orders
        FROM orders;
        """

    # ---------------------------------------------------------
    # 12. ORDERS BY STATUS
    # ---------------------------------------------------------
    if (
        "orders by status" in question_lower
        or "order status" in question_lower
        or "cancelled orders" in question_lower
        or "delivered orders" in question_lower
        or "pending orders" in question_lower
    ):
        return """
        SELECT
            order_status,
            COUNT(*) AS order_count
        FROM orders
        GROUP BY order_status
        ORDER BY order_count DESC;
        """

    # ---------------------------------------------------------
    # 13. SALES BY PAYMENT METHOD
    # ---------------------------------------------------------
    if (
        "sales by payment" in question_lower
        or "revenue by payment" in question_lower
        or "payment method" in question_lower
    ):
        return """
        SELECT
            o.payment_method,
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_sales
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered'
        GROUP BY o.payment_method
        ORDER BY total_sales DESC;
        """

    # ---------------------------------------------------------
    # 14. TOTAL QUANTITY SOLD
    # ---------------------------------------------------------
    if (
        "total quantity sold" in question_lower
        or "how many products were sold" in question_lower
        or "quantity sold" in question_lower
    ):
        return """
        SELECT
            SUM(oi.quantity) AS total_quantity_sold
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered';
        """

    # ---------------------------------------------------------
    # 15. AVERAGE ORDER VALUE
    # ---------------------------------------------------------
    if (
        "average order value" in question_lower
        or "aov" in question_lower
        or "average order" in question_lower
    ):
        return """
        SELECT
            AVG(order_total) AS average_order_value
        FROM (
            SELECT
                o.order_id,
                SUM(
                    oi.quantity * oi.unit_price *
                    (1 - oi.discount / 100)
                ) AS order_total
            FROM orders o
            JOIN order_items oi
                ON o.order_id = oi.order_id
            WHERE o.order_status = 'Delivered'
            GROUP BY o.order_id
        ) AS order_totals;
        """

    # ---------------------------------------------------------
    # 16. MONTHLY SALES TREND
    # ---------------------------------------------------------
    if (
        "monthly sales" in question_lower
        or "monthly revenue" in question_lower
        or "sales by month" in question_lower
        or "revenue by month" in question_lower
    ):
        return """
        SELECT
            DATE_TRUNC('month', o.order_date) AS month,
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_sales
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'Delivered'
        GROUP BY month
        ORDER BY month;
        """

    # ---------------------------------------------------------
    # 17. SALES BY CATEGORY
    # ---------------------------------------------------------
    if (
        "sales by category" in question_lower
        or "revenue by category" in question_lower
        or "category sales" in question_lower
    ):
        return """
        SELECT
            p.category,
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount / 100)
            ) AS total_sales
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        JOIN products p
            ON oi.product_id = p.product_id
        WHERE o.order_status = 'Delivered'
        GROUP BY p.category
        ORDER BY total_sales DESC;
        """

    # ---------------------------------------------------------
    # 18. UNKNOWN QUESTION
    # ---------------------------------------------------------
    return None