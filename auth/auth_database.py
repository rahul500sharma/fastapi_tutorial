from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

MSSQL_SERVER = r"SANDEEP-PC\SANDEEPPC"
MSSQL_DATABASE = "fastapi_db"
MSSQL_DRIVER = "ODBC Driver 17 for SQL Server"

ODBC_CONNECTION = (
    f"DRIVER={{{MSSQL_DRIVER}}};"
    f"SERVER={MSSQL_SERVER};"
    f"DATABASE={MSSQL_DATABASE};"
    "Trusted_Connection=yes;"
)

DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={quote_plus(ODBC_CONNECTION)}"

# Connection
engine = create_engine(DATABASE_URL)

# Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# base
Base = declarative_base()
