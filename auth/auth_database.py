import os
from urllib.parse import quote_plus

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

MSSQL_SERVER = os.getenv("MSSQL_SERVER", r"SANDEEP-PC\SANDEEPPC")
MSSQL_DATABASE = os.getenv("MSSQL_DATABASE", "fastapi_db")
MSSQL_DRIVER = os.getenv("MSSQL_DRIVER", "ODBC Driver 17 for SQL Server")
MSSQL_USER = os.getenv("MSSQL_USER")
MSSQL_PASSWORD = os.getenv("MSSQL_PASSWORD")

if bool(MSSQL_USER) != bool(MSSQL_PASSWORD):
    raise ValueError("MSSQL_USER and MSSQL_PASSWORD must be set together.")


def _odbc_value(value: str) -> str:
    return "{" + value.replace("}", "}}") + "}"


if MSSQL_USER and MSSQL_PASSWORD:
    ODBC_CONNECTION = (
        f"DRIVER={{{MSSQL_DRIVER}}};"
        f"SERVER={MSSQL_SERVER};"
        f"DATABASE={MSSQL_DATABASE};"
        f"UID={_odbc_value(MSSQL_USER)};"
        f"PWD={_odbc_value(MSSQL_PASSWORD)};"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )
else:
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
