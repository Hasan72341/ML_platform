from sqlalchemy import create_engine
import os

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://hasan@localhost:5432/ml_platforms"
)

engine = create_engine(DB_URL)
