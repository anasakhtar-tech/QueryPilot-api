from sqlalchemy import create_engine, text
from app.config import ALLOWED_TABLES, DATABASE_URL, QUERY_TIMEOUT_MS

engine = create_engine(DATABASE_URL, pool_pre_ping=True)


def get_schema_summary() -> str:
    sql = text("""
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position
    """)
    with engine.connect() as conn:
        rows = conn.execute(sql).fetchall()

    tables: dict[str, list[str]] = {}
    for table_name, column_name, data_type in rows:
        if table_name not in ALLOWED_TABLES:
            continue
        if table_name not in tables:
            tables[table_name] = []
        tables[table_name].append(f"{column_name} ({data_type})")

    lines = []
    for table_name, cols in tables.items():
        lines.append(f"- {table_name}: {', '.join(cols)}")
    return "\n".join(lines)


def run_readonly_sql(safe_sql: str) -> list[dict]:
    with engine.connect() as conn:
        conn.execute(text("SET TRANSACTION READ ONLY"))
        conn.execute(text(f"SET LOCAL statement_timeout = {QUERY_TIMEOUT_MS}"))
        result = conn.execute(text(safe_sql))
        return [dict(row._mapping) for row in result]


if __name__ == "__main__":
    print(get_schema_summary())
