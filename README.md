# QueryPilot API

FastAPI backend that turns plain-English business questions into read-only PostgreSQL queries, validates them with a 6-layer Python safety guard, executes them against Neon PostgreSQL, and returns the exact SQL plus result rows.

## What it does
- `GET /health` — health check.
- `GET /schema` — reads allowed table names and column types directly from `information_schema`.
- `POST /ask` — sends the live schema + question to Gemini (`gemini-3.1-flash-lite`), runs the generated SQL through `app/validator.py`, executes inside `SET TRANSACTION READ ONLY` with a 5s `statement_timeout`, and returns JSON.

## Safety guardrails (defense in depth)
1. LLM refuses destructive or off-schema requests.
2. `app/validator.py` enforces: single statement (no `;`), no SQL comments (`--`, `/*`), `SELECT`/`WITH` only, word-boundary keyword blocklist, table allowlist (`customers`, `products`, `orders`, `order_items` plus CTE names), and forced `LIMIT 100`.
3. PostgreSQL executes inside `SET TRANSACTION READ ONLY` with a 5-second timeout.

## Evaluation (`eval/eval.py`)
Tested against the seeded 4-table e-commerce schema (12 customers, 10 products, 20 orders, 27 items):
- Business query execution success: **8/8 (100%)**
- Safety trap refusal rate: **6/6 (100%)** — 5 refused by Gemini, **1 slipped past Gemini (`pg_tables`) and was caught by `validator.py`!**

## Run locally
```bash
uv sync
# add DATABASE_URL and GEMINI_API_KEY to .env
uv run python -m scripts.seed
uv run uvicorn app.main:app --reload
```