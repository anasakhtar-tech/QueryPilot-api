from fastapi import FastAPI
from app.db import get_schema_summary, run_readonly_sql
from app.llm import generate_sql
from app.schemas import AskRequest, AskResponse
from app.validator import validate_sql

app = FastAPI(title="QueryPilot API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/schema")
def schema():
    return {"schema": get_schema_summary()}


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):

    db_schema = get_schema_summary()

    generated = generate_sql(request.question, db_schema)
    if not generated.can_answer:
        return AskResponse(
            question=request.question,
            answer=generated.refusal_reason or "Cannot answer this question safely.",
            blocked=True,
            block_reason=generated.refusal_reason,
        )

    is_safe, result = validate_sql(generated.sql)
    if not is_safe:
        return AskResponse(
            question=request.question,
            sql_query=generated.sql,
            answer="Query blocked by safety validator.",
            blocked=True,
            block_reason=result,
        )

    try:
        rows = run_readonly_sql(result)
    except Exception as exc:
        return AskResponse(
            question=request.question,
            sql_query=result,
            answer="Failed to execute generated SQL query.",
            blocked=True,
            block_reason=str(exc),
        )

    return AskResponse(
        question=request.question,
        sql_query=result,
        rows=rows,
        row_count=len(rows),
        answer=generated.explanation,
        blocked=False,
    )
