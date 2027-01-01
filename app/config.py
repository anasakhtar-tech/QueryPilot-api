import os
from dotenv import load_dotenv

load_dotenv()


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not Found at .env !!!")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not Found at .env !!!")

if DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgresql://", "postgresql+psycopg://", 1)
elif DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://", "postgresql+psycopg://", 1)

ALLOWED_TABLES = {"customers", "products", "orders", "order_items"}

MAX_ROWS = 100

QUERY_TIMEOUT_MS = 5000

print("DATABASE_URL was found : success")
print("GEMINI_API_KEY was found : success")
