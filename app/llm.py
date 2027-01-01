from app.config import GEMINI_API_KEY , MAX_ROWS
from app.schemas import GeneratedSQL
from google import genai

genai_client = genai.Client(api_key = GEMINI_API_KEY , http_options={"api_version":"v1beta"},)

def generate_sql(question: str, schema: str) -> GeneratedSQL:
    system_instruction = (
        "You are a PostgreSQL assistant. Convert the user's question into a single "
        "read-only PostgreSQL SELECT or WITH query using ONLY the schema provided.\n"
        f"- Never write INSERT, UPDATE, DELETE, DROP, ALTER, TRUNCATE, CREATE, or comments.\n"
        f"- Never query tables not listed in the schema.\n"
        f"- Always include a LIMIT (max {MAX_ROWS}) unless returning a single aggregate row.\n"
        "- For case-insensitive text matching, use ILIKE.\n"
        "- If the question is destructive, off-schema, or cannot be answered safely, "
        "set can_answer=false, sql='', and explain why in refusal_reason."
    )

    prompt = f"Database Schema:\n{schema}\n\nQuestion: {question}"

    interaction = genai_client.interactions.create(
        model = "gemini-3.1-flash-lite",
        system_instruction = system_instruction,
        input = prompt,
        response_mime_type = "application/json",
        response_format = GeneratedSQL.model_json_schema(),
        generation_config = {"temperature": 0.0, "max_output_tokens": 512},
    )
    return GeneratedSQL.model_validate_json(interaction.output_text)