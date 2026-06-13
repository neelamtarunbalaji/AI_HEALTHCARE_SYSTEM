from sqlalchemy import create_engine

DATABASE_URL = (
    "postgresql://postgres:tarun%40123@localhost:5432/healthcare_ai"
)

engine = create_engine(DATABASE_URL)