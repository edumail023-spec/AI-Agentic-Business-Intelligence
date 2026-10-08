from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import text

from src.agents.question_router import route_question
from src.agents.sql_generator import generate_sql
from src.tools.sql_validator import validate_sql
from src.tools.sql_executor import execute_sql
from src.analytics.answer_engine import generate_business_answer
from src.analytics.chart_engine import generate_chart
from src.rag.retriever import search_documents
from src.database.connection import engine
from src.utils.logger import get_logger


# ---------------------------------------------------------
# LOGGER
# ---------------------------------------------------------

logger = get_logger(__name__)


# ---------------------------------------------------------
# FASTAPI APPLICATION
# ---------------------------------------------------------

app = FastAPI(
    title="ShopSphere AI Business Intelligence API",
    description="AI-powered business intelligence API",
    version="1.0.0"
)


# ---------------------------------------------------------
# REQUEST MODEL
# ---------------------------------------------------------

class QuestionRequest(BaseModel):
    question: str


# ---------------------------------------------------------
# HOME
# ---------------------------------------------------------

@app.get("/")
def home():

    return {
        "project": "ShopSphere AI Business Intelligence",
        "status": "running",
        "version": "1.0.0",
        "features": [
            "Natural Language to SQL",
            "Question Routing",
            "SQL Validation",
            "PostgreSQL Analytics",
            "Business Insights",
            "Chart Generation",
            "RAG Business Policies",
            "Hybrid SQL + RAG"
        ]
    }


# ---------------------------------------------------------
# HEALTH CHECK
# ---------------------------------------------------------

@app.get("/health")
def health_check():

    try:

        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "api": "running",
            "database": "connected"
        }

    except Exception as error:

        return {
            "status": "unhealthy",
            "api": "running",
            "database": "disconnected",
            "error": str(error)
        }


# ---------------------------------------------------------
# SQL PROCESSING
# ---------------------------------------------------------

def process_sql_question(question):

    logger.info("Generating SQL...")

    sql_query = generate_sql(question)

    if sql_query is None:

        logger.warning("Could not generate SQL.")

        return {
            "type": "unknown",
            "message": "I could not understand this business question."
        }

    logger.info(f"Generated SQL: {sql_query}")

    # Validate SQL

    is_safe, validation_message = validate_sql(sql_query)

    if not is_safe:

        logger.warning(
            f"SQL validation failed: {validation_message}"
        )

        return {
            "type": "sql",
            "error": validation_message
        }

    # Execute SQL

    columns, rows = execute_sql(sql_query)

    if rows is None:

        logger.error("SQL execution failed.")

        return {
            "type": "sql",
            "error": "Unable to execute SQL query."
        }

    logger.info("SQL query executed successfully.")

    # Generate business answer

    result = generate_business_answer(
        question,
        columns,
        rows
    )

    # Generate chart

    chart = generate_chart(
        question,
        columns,
        rows
    )

    return {
        "type": "sql",
        "sql": sql_query,
        "answer": result["answer"],
        "insight": result["insight"],
        "recommendation": result["recommendation"],
        "chart": chart,
        "columns": list(columns),
        "rows": [list(row) for row in rows]
    }


# ---------------------------------------------------------
# RAG PROCESSING
# ---------------------------------------------------------

def process_rag_question(question):

    logger.info("Searching business policies...")

    results = search_documents(question)

    return {
        "type": "rag",
        "results": results[:3]
    }


# ---------------------------------------------------------
# HYBRID PROCESSING
# ---------------------------------------------------------

def process_hybrid_question(question):

    logger.info("Processing hybrid SQL + RAG question.")

    # -----------------------------------------------------
    # STEP 1: BUSINESS DATA ANALYSIS
    # -----------------------------------------------------

    sql_result = process_sql_question(question)

    # -----------------------------------------------------
    # STEP 2: POLICY SEARCH
    # -----------------------------------------------------

    rag_results = search_documents(question)

    # -----------------------------------------------------
    # STEP 3: EXTRACT POLICY INFORMATION
    # -----------------------------------------------------

    policy_context = []

    for result in rag_results[:3]:

        if isinstance(result, dict):

            text_content = (
                result.get("text")
                or result.get("content")
                or result.get("document")
                or ""
            )

            if text_content:
                policy_context.append(text_content)

        elif isinstance(result, str):

            policy_context.append(result)

    # -----------------------------------------------------
    # STEP 4: CREATE COMBINED RESPONSE
    # -----------------------------------------------------

    if sql_result.get("type") == "sql":

        business_answer = sql_result.get(
            "answer",
            "Business analysis completed."
        )

        business_insight = sql_result.get(
            "insight",
            ""
        )

        business_recommendation = sql_result.get(
            "recommendation",
            ""
        )

    else:

        business_answer = sql_result.get(
            "message",
            "Business analysis could not be completed."
        )

        business_insight = ""
        business_recommendation = ""

    # -----------------------------------------------------
    # POLICY SUMMARY
    # -----------------------------------------------------

    if policy_context:

        policy_summary = "Relevant company policy information was found."

    else:

        policy_summary = (
            "No directly relevant company policy "
            "information was found."
        )

    # -----------------------------------------------------
    # FINAL HYBRID RESPONSE
    # -----------------------------------------------------

    return {
        "type": "hybrid",
        "question": question,

        "business_analysis": {
            "answer": business_answer,
            "insight": business_insight,
            "recommendation": business_recommendation,
            "chart": sql_result.get("chart")
        },

        "policy_analysis": {
            "summary": policy_summary,
            "context": policy_context
        }
    }


# ---------------------------------------------------------
# ASK QUESTION
# ---------------------------------------------------------

@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    logger.info(f"Received question: {question}")

    # -----------------------------------------------------
    # ROUTE QUESTION
    # -----------------------------------------------------

    route = route_question(question)

    logger.info(f"Question routed to: {route}")

    # -----------------------------------------------------
    # SQL
    # -----------------------------------------------------

    if route == "sql":

        result = process_sql_question(question)

        result["question"] = question
        result["route"] = "sql"

        return result

    # -----------------------------------------------------
    # RAG
    # -----------------------------------------------------

    if route == "rag":

        result = process_rag_question(question)

        result["question"] = question
        result["route"] = "rag"

        return result

    # -----------------------------------------------------
    # HYBRID
    # -----------------------------------------------------

    if route == "hybrid":

        result = process_hybrid_question(question)

        result["route"] = "hybrid"

        return result

    # -----------------------------------------------------
    # UNKNOWN
    # -----------------------------------------------------

    return {
        "question": question,
        "route": "unknown",
        "type": "unknown",
        "message": (
            "I could not understand this question. "
            "Please ask a business-related question "
            "about sales, customers, products, orders, "
            "or company policies."
        )
    }