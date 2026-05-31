from sqlalchemy import create_engine

DATABASE_URL = (
    "postgresql://postgres:Patel%401234@localhost:5432/storedb"
)

engine = create_engine(
    DATABASE_URL,
    echo=False
)