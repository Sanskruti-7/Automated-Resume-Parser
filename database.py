from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String
)
engine = create_engine("sqlite:///resumes.db")

metadata = MetaData()

candidates = Table(
    "candidates",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String),
    Column("email", String),
    Column("phone", String),
    Column("skills", String)
)

metadata.create_all(engine)

print("Database Created Successfully")