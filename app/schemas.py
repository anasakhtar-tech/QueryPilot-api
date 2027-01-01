from pydantic import BaseModel, Field


class GeneratedSQL(BaseModel):
    can_answer: bool = Field(..., description="True if answered else False")
    sql: str = Field(..., description="A single read-only PostgreSQL SELECT or WITH query. Empty string if can_answer is False")
    explanation: str = Field(...)
    refusal_reason: str | None = Field(
        None, description="Short explanation if can_answer is False, else null.")


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)


class AskResponse(BaseModel):
    question: str
    sql_query: str | None = None
    rows: list[dict] = Field(default_factory=list)
    row_count: int = 0
    answer: str
    blocked: bool = False
    block_reason: str | None = None
