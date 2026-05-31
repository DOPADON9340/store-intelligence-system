from sqlalchemy import create_engine

DATABASE_URL = (
    "postgresql://neondb_owner:npg_Rm7Di1tzOxlU@ep-solitary-mud-aq8szcp5-pooler.c-8.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
)

engine = create_engine(
    DATABASE_URL,
    echo=False
)