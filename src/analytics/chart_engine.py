import os
import re

import pandas as pd
import plotly.express as px


CHART_DIR = "data/processed/charts"

os.makedirs(CHART_DIR, exist_ok=True)


def generate_chart(question, columns, rows):
    """
    Generate an interactive Plotly chart based on the
    business question and SQL result.
    """

    if not rows:
        return None

    question_lower = question.lower().strip()

    try:
        df = pd.DataFrame(rows, columns=columns)

        # ---------------------------------------------------------
        # 1. SALES BY REGION
        # ---------------------------------------------------------
        if (
            "sales by region" in question_lower
            or "revenue by region" in question_lower
            or "region has the highest sales" in question_lower
            or "highest sales region" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                fig = px.bar(
                    df,
                    x=x_column,
                    y=y_column,
                    title="Sales by Region",
                    labels={
                        x_column: "Region",
                        y_column: "Revenue"
                    }
                )

                fig.update_layout(
                    xaxis_title="Region",
                    yaxis_title="Revenue",
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "sales_by_region.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 2. SALES BY CATEGORY
        # ---------------------------------------------------------
        if (
            "sales by category" in question_lower
            or "revenue by category" in question_lower
            or "category sales" in question_lower
            or "highest sales category" in question_lower
            or "best category" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                fig = px.bar(
                    df,
                    x=x_column,
                    y=y_column,
                    title="Sales by Category",
                    labels={
                        x_column: "Category",
                        y_column: "Revenue"
                    }
                )

                fig.update_layout(
                    xaxis_title="Category",
                    yaxis_title="Revenue",
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "sales_by_category.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 3. TOP PRODUCTS
        # ---------------------------------------------------------
        if (
            "top products" in question_lower
            or "best selling products" in question_lower
            or "top 10 products" in question_lower
            or "best products" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                fig = px.bar(
                    df,
                    x=y_column,
                    y=x_column,
                    orientation="h",
                    title="Top 10 Products",
                    labels={
                        x_column: "Product",
                        y_column: "Revenue"
                    }
                )

                fig.update_layout(
                    xaxis_title="Revenue",
                    yaxis_title="Product",
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "top_products.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 4. PAYMENT METHOD
        # ---------------------------------------------------------
        if (
            "payment method" in question_lower
            or "sales by payment" in question_lower
            or "revenue by payment" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                fig = px.bar(
                    df,
                    x=x_column,
                    y=y_column,
                    title="Sales by Payment Method",
                    labels={
                        x_column: "Payment Method",
                        y_column: "Revenue"
                    }
                )

                fig.update_layout(
                    xaxis_title="Payment Method",
                    yaxis_title="Revenue",
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "sales_by_payment_method.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 5. ORDER STATUS
        # ---------------------------------------------------------
        if (
            "orders by status" in question_lower
            or "order status" in question_lower
            or "cancelled orders" in question_lower
            or "delivered orders" in question_lower
            or "pending orders" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                fig = px.pie(
                    df,
                    names=x_column,
                    values=y_column,
                    title="Order Status Distribution"
                )

                fig.update_layout(
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "order_status.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 6. CUSTOMER COUNT BY CITY
        # ---------------------------------------------------------
        if (
            "customers by city" in question_lower
            or "customer count by city" in question_lower
            or "which city has the most customers" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                fig = px.bar(
                    df,
                    x=x_column,
                    y=y_column,
                    title="Customers by City",
                    labels={
                        x_column: "City",
                        y_column: "Customers"
                    }
                )

                fig.update_layout(
                    xaxis_title="City",
                    yaxis_title="Customers",
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "customers_by_city.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 7. CUSTOMER COUNT BY REGION
        # ---------------------------------------------------------
        if (
            "customers by region" in question_lower
            or "which region has the most customers" in question_lower
            or "customer count by region" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                fig = px.bar(
                    df,
                    x=x_column,
                    y=y_column,
                    title="Customers by Region",
                    labels={
                        x_column: "Region",
                        y_column: "Customers"
                    }
                )

                fig.update_layout(
                    xaxis_title="Region",
                    yaxis_title="Customers",
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "customers_by_region.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 8. MONTHLY SALES
        # ---------------------------------------------------------
        if (
            "monthly sales" in question_lower
            or "monthly revenue" in question_lower
            or "sales by month" in question_lower
            or "revenue by month" in question_lower
        ):
            if len(df.columns) >= 2:

                x_column = df.columns[0]
                y_column = df.columns[1]

                df[x_column] = pd.to_datetime(
                    df[x_column],
                    errors="coerce"
                )

                df = df.sort_values(x_column)

                fig = px.line(
                    df,
                    x=x_column,
                    y=y_column,
                    markers=True,
                    title="Monthly Sales Trend",
                    labels={
                        x_column: "Month",
                        y_column: "Revenue"
                    }
                )

                fig.update_layout(
                    xaxis_title="Month",
                    yaxis_title="Revenue",
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "monthly_sales.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 9. YEAR / MONTH REVENUE
        # ---------------------------------------------------------
        if (
            "sales" in question_lower
            or "revenue" in question_lower
        ):
            if (
                len(df.columns) == 1
                and pd.api.types.is_numeric_dtype(df.iloc[:, 0])
            ):
                value = float(df.iloc[0, 0])

                chart_df = pd.DataFrame({
                    "Metric": ["Revenue"],
                    "Value": [value]
                })

                fig = px.bar(
                    chart_df,
                    x="Metric",
                    y="Value",
                    title="Revenue",
                    labels={
                        "Metric": "Metric",
                        "Value": "Revenue"
                    }
                )

                fig.update_layout(
                    template="plotly_white"
                )

                file_path = os.path.join(
                    CHART_DIR,
                    "revenue.html"
                )

                fig.write_html(file_path)

                return file_path

        # ---------------------------------------------------------
        # 10. NO SUITABLE CHART
        # ---------------------------------------------------------
        return None

    except Exception as error:
        print("Chart generation failed!")
        print(error)
        return None