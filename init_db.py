import os

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from auth import models


def initialize_database() -> None:
    server = os.environ["MSSQL_SERVER"]
    database = os.environ["MSSQL_DATABASE"]
    driver = os.environ["MSSQL_DRIVER"]
    admin_password = os.environ["MSSQL_PASSWORD"]
    app_username = os.environ["MSSQL_APP_USER"]
    app_password = os.environ["MSSQL_APP_PASSWORD"]

    master_url = URL.create(
        "mssql+pyodbc",
        username="sa",
        password=admin_password,
        host=server,
        database="master",
        query={
            "driver": driver,
            "Encrypt": "yes",
            "TrustServerCertificate": "yes",
        },
    )
    master_engine = create_engine(master_url)
    try:
        with master_engine.connect().execution_options(
            isolation_level="AUTOCOMMIT"
        ) as connection:
            connection.execute(
                text(
                    """
                    DECLARE @database_name sysname = :database_name;
                    IF DB_ID(@database_name) IS NULL
                    BEGIN
                        DECLARE @sql nvarchar(max) =
                            N'CREATE DATABASE ' + QUOTENAME(@database_name);
                        EXEC(@sql);
                    END;
                    """
                ),
                {"database_name": database},
            )

            connection.execute(
                text(
                    """
                    DECLARE @login_name sysname = :login_name;
                    DECLARE @login_password nvarchar(128) = :login_password;
                    IF SUSER_ID(@login_name) IS NULL
                    BEGIN
                        DECLARE @sql nvarchar(max) =
                            N'CREATE LOGIN ' + QUOTENAME(@login_name)
                            + N' WITH PASSWORD = '
                            + QUOTENAME(@login_password, '''')
                            + N', CHECK_POLICY=OFF';
                        EXEC(@sql);
                    END;
                    """
                ),
                {"login_name": app_username, "login_password": app_password},
            )
    finally:
        master_engine.dispose()

    database_url = URL.create(
        "mssql+pyodbc",
        username="sa",
        password=admin_password,
        host=server,
        database=database,
        query={
            "driver": driver,
            "Encrypt": "yes",
            "TrustServerCertificate": "yes",
        },
    )
    database_engine = create_engine(database_url)
    try:
        with database_engine.begin() as database_connection:
            database_connection.execute(
                text(
                    """
                    DECLARE @login_name sysname = :login_name;
                    IF DATABASE_PRINCIPAL_ID(@login_name) IS NULL
                    BEGIN
                        DECLARE @sql nvarchar(max) =
                            N'CREATE USER ' + QUOTENAME(@login_name)
                            + N' FOR LOGIN ' + QUOTENAME(@login_name);
                        EXEC(@sql);
                    END;
                    IF IS_ROLEMEMBER(N'db_datareader', @login_name) <> 1
                    BEGIN
                        SET @sql =
                            N'ALTER ROLE db_datareader ADD MEMBER '
                            + QUOTENAME(@login_name);
                        EXEC(@sql);
                    END;
                    IF IS_ROLEMEMBER(N'db_datawriter', @login_name) <> 1
                    BEGIN
                        SET @sql =
                            N'ALTER ROLE db_datawriter ADD MEMBER '
                            + QUOTENAME(@login_name);
                        EXEC(@sql);
                    END;
                    """
                ),
                {"login_name": app_username},
            )

        models.User.__table__.metadata.create_all(bind=database_engine)
    finally:
        database_engine.dispose()

    app_url = URL.create(
        "mssql+pyodbc",
        username=app_username,
        password=app_password,
        host=server,
        database=database,
        query={
            "driver": driver,
            "Encrypt": "yes",
            "TrustServerCertificate": "yes",
        },
    )
    app_engine = create_engine(app_url)
    try:
        with app_engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    finally:
        app_engine.dispose()


if __name__ == "__main__":
    initialize_database()
