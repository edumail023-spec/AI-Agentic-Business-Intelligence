import os
import requests
import streamlit as st
import streamlit.components.v1 as components


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="ShopSphere AI Business Intelligence",
    page_icon="📊",
    layout="wide"
)


# ---------------------------------------------------------
# API CONFIGURATION
# ---------------------------------------------------------

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)


# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    .main-title {
        font-size: 40px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 18px;
        margin-bottom: 25px;
    }

    .result-box {
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #ddd;
        margin-bottom: 15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

st.markdown(
    '<div class="main-title">📊 ShopSphere AI Business Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask business questions in natural language and get data-driven insights.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:

    st.header("⚙️ System")

    st.write("**Backend:** FastAPI")

    st.write("**Database:** PostgreSQL")

    st.write("**Analytics:** Pandas + SQL")

    st.write("**Visualization:** Plotly")

    st.write("**Knowledge:** RAG")

    st.divider()

    st.header("💡 Example Questions")

    st.write(
        "• Which region has the highest sales?"
    )

    st.write(
        "• What are the top products?"
    )

    st.write(
        "• What is the return policy?"
    )

    st.write(
        "• Which region has the highest sales and what does the marketing policy recommend?"
    )


# ---------------------------------------------------------
# QUESTION INPUT
# ---------------------------------------------------------

st.subheader("Ask a Business Question")

question = st.text_area(
    "Enter your question:",
    placeholder=(
        "Example: Which region has the highest sales?"
    ),
    height=100
)


# ---------------------------------------------------------
# ASK BUTTON
# ---------------------------------------------------------

if st.button(
    "🔍 Analyze",
    use_container_width=True
):

    if not question.strip():

        st.warning(
            "Please enter a business question."
        )

    else:

        with st.spinner(
            "Analyzing your question..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "question": question
                    },
                    timeout=60
                )

                if response.status_code != 200:

                    st.error(
                        "The API returned an error."
                    )

                    st.code(
                        response.text
                    )

                else:

                    result = response.json()

                    route = result.get(
                        "route",
                        "unknown"
                    )

                    # -------------------------------------------------
                    # ROUTE
                    # -------------------------------------------------

                    st.subheader("🧠 Question Type")

                    if route == "sql":

                        st.success(
                            "SQL Business Analysis"
                        )

                    elif route == "rag":

                        st.info(
                            "Business Policy / RAG"
                        )

                    elif route == "hybrid":

                        st.warning(
                            "Hybrid: Business Data + Policy"
                        )

                    else:

                        st.error(
                            "Unknown Question"
                        )

                    # -------------------------------------------------
                    # SQL RESULT
                    # -------------------------------------------------

                    if route == "sql":

                        st.subheader(
                            "📌 Business Answer"
                        )

                        st.write(
                            result.get(
                                "answer",
                                "No answer available."
                            )
                        )

                        st.subheader(
                            "💡 Business Insight"
                        )

                        st.write(
                            result.get(
                                "insight",
                                "No insight available."
                            )
                        )

                        st.subheader(
                            "🎯 Recommendation"
                        )

                        st.write(
                            result.get(
                                "recommendation",
                                "No recommendation available."
                            )
                        )

                        # SQL

                        with st.expander(
                            "View Generated SQL"
                        ):

                            st.code(
                                result.get(
                                    "sql",
                                    ""
                                ),
                                language="sql"
                            )

                        # Chart

                        chart_path = result.get(
                            "chart"
                        )

                        if chart_path:

                            st.subheader(
                                "📊 Visualization"
                            )

                            if os.path.exists(
                                chart_path
                            ):

                                with open(
                                    chart_path,
                                    "r",
                                    encoding="utf-8"
                                ) as file:

                                    chart_html = file.read()

                                components.html(
                                    chart_html,
                                    height=600,
                                    scrolling=True
                                )

                            else:

                                st.info(
                                    "Chart was generated but "
                                    "could not be displayed."
                                )

                    # -------------------------------------------------
                    # RAG RESULT
                    # -------------------------------------------------

                    elif route == "rag":

                        st.subheader(
                            "📚 Business Policy Information"
                        )

                        results = result.get(
                            "results",
                            []
                        )

                        if results:

                            for index, item in enumerate(
                                results,
                                start=1
                            ):

                                st.markdown(
                                    f"### Policy Result {index}"
                                )

                                if isinstance(
                                    item,
                                    dict
                                ):

                                    content = (
                                        item.get("text")
                                        or item.get("content")
                                        or item.get("document")
                                        or str(item)
                                    )

                                    st.write(
                                        content
                                    )

                                else:

                                    st.write(
                                        item
                                    )

                                st.divider()

                        else:

                            st.info(
                                "No relevant policy information found."
                            )

                    # -------------------------------------------------
                    # HYBRID RESULT
                    # -------------------------------------------------

                    elif route == "hybrid":

                        business_analysis = result.get(
                            "business_analysis",
                            {}
                        )

                        policy_analysis = result.get(
                            "policy_analysis",
                            {}
                        )

                        st.subheader(
                            "📊 Business Analysis"
                        )

                        st.write(
                            business_analysis.get(
                                "answer",
                                "No business answer available."
                            )
                        )

                        st.subheader(
                            "💡 Business Insight"
                        )

                        st.write(
                            business_analysis.get(
                                "insight",
                                "No insight available."
                            )
                        )

                        st.subheader(
                            "🎯 Business Recommendation"
                        )

                        st.write(
                            business_analysis.get(
                                "recommendation",
                                "No recommendation available."
                            )
                        )

                        st.subheader(
                            "📚 Policy Context"
                        )

                        st.write(
                            policy_analysis.get(
                                "summary",
                                "No policy summary available."
                            )
                        )

                        policy_context = policy_analysis.get(
                            "context",
                            []
                        )

                        for item in policy_context:

                            st.info(
                                str(item)
                            )

                        # Hybrid chart

                        chart_path = business_analysis.get(
                            "chart"
                        )

                        if chart_path:

                            st.subheader(
                                "📊 Visualization"
                            )

                            if os.path.exists(
                                chart_path
                            ):

                                with open(
                                    chart_path,
                                    "r",
                                    encoding="utf-8"
                                ) as file:

                                    chart_html = file.read()

                                components.html(
                                    chart_html,
                                    height=600,
                                    scrolling=True
                                )

                    # -------------------------------------------------
                    # UNKNOWN
                    # -------------------------------------------------

                    else:

                        st.warning(
                            result.get(
                                "message",
                                "I could not understand the question."
                            )
                        )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Could not connect to the ShopSphere API. "
                    "Make sure the API container is running."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "The request timed out. "
                    "Please try again."
                )

            except Exception as error:

                st.error(
                    f"Unexpected error: {error}"
                )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.caption(
    "ShopSphere AI Business Intelligence Platform | "
    "Python • FastAPI • PostgreSQL • SQL • RAG • Plotly"
)