from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models.model import Base

DATABASE_URL = (
    "mssql+pyodbc://USER:PASSWORD@SERVER/DATABASE"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&TrustServerCertificate=yes"
)

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


def create_database_tables():
    Base.metadata.create_all(bind=engine)