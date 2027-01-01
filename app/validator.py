import re
from app.config import ALLOWED_TABLES, MAX_ROWS

FORBIDDEN_KEYWORDS = [
    "INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "TRUNCATE",
    "CREATE", "GRANT", "REVOKE", "COPY", "EXEC", "PG_SLEEP",
    "PG_TERMINATE_BACKEND",
]


def validate_sql(raw_sql: str) -> tuple[bool, str]:

    if not raw_sql or not raw_sql.strip():
        return (False, "Empty query received")

    query = raw_sql.strip().rstrip(";").strip()
    if not query:
        return (False, "Empty query received.")
    if ";" in query:
        return (False, "Multiple SQL statements are not allowed.")

    if "--" in query or "*/" in query or "/*" in query:
        return (False, "SQL comments are not allowed")

    upper_sql = query.upper()
    if upper_sql.split()[0] not in ("SELECT", "WITH"):
        return (False, "Only SELECT or WITH queries are allowed.")

    for kw in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{kw}\b", upper_sql):
            return (False, f"Forbidden keyword detected: {kw}")

    cte_names = {
        m.lower()
        for m in re.findall(r"(?:\bWITH\b|,)\s*([a-zA-Z_][a-zA-Z0-9_]*)\s+AS\s*\(", query, re.IGNORECASE)
    }
    referenced = {
        m.lower().split(".")[-1]
        for m in re.findall(r"\b(?:FROM|JOIN)\s+([a-zA-Z_][a-zA-Z0-9_.]*)", query, re.IGNORECASE)
    }

    allowed = {t.lower() for t in ALLOWED_TABLES} | cte_names
    unauthorized = referenced - allowed
    if unauthorized:
        return (False, f"Access to table not allowed: {', '.join(sorted(unauthorized))}")

    if not re.search(r"\bLIMIT\b", upper_sql):
        query = f"{query} LIMIT {MAX_ROWS}"

    return (True, query)
