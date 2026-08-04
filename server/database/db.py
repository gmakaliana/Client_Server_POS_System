"""
GeoMaka POS Database Manager

File:
    server/database/db.py

Purpose:
    Provide centralized PostgreSQL database
    connection management for GeoMaka POS Server.

Responsibilities:
    - Create database connection pool.
    - Provide database connections.
    - Execute queries.
    - Manage transactions.
    - Handle database errors safely.

Company:
    GeoMaka Technologies
"""


import psycopg2

from psycopg2 import pool

from psycopg2.extras import RealDictCursor


# Import database configuration.

from server.database.database_config import (
    get_database_configuration
)


# Import logging functions.

from server.logs.logger import (
    log_info,
    log_error
)



# ==========================================================
# Database Connection Pool
# ==========================================================

database_pool = None



# ==========================================================
# Initialize Database Pool
# ==========================================================

def initialize_database_pool():
    """
    Create PostgreSQL connection pool.

    This function should be called when
    the GeoMaka POS Server starts.

    Returns:
        bool:
            True if successful.
            False if failed.
    """

    global database_pool


    try:

        config = get_database_configuration()


        database_pool = pool.SimpleConnectionPool(
            1,
            20,
            database=config["database"],
            user=config["user"],
            password=config["password"],
            host=config["host"],
            port=config["port"]
        )


        log_info(
            "PostgreSQL connection pool initialized."
        )


        return True


    except Exception as error:

        log_error(
            f"Database pool initialization failed: {error}"
        )


        return False



# ==========================================================
# Get Database Connection
# ==========================================================

def get_database_connection():
    """
    Get a connection from the pool.

    Returns:
        PostgreSQL connection object.
        None if unavailable.
    """

    global database_pool


    try:

        if database_pool is None:

            initialize_database_pool()


        return database_pool.getconn()


    except Exception as error:

        log_error(
            f"Could not get database connection: {error}"
        )


        return None



# ==========================================================
# Return Database Connection
# ==========================================================

def release_database_connection(connection):
    """
    Return connection back to pool.

    Args:
        connection:
            PostgreSQL connection object.
    """

    global database_pool


    try:

        if database_pool:

            database_pool.putconn(
                connection
            )


    except Exception as error:

        log_error(
            f"Could not release database connection: {error}"
        )



# ==========================================================
# Execute Select Queries
# ==========================================================

def fetch_query(query, parameters=None):
    """
    Execute SELECT query.

    Args:
        query:
            SQL statement.

        parameters:
            Query parameters.

    Returns:
        list:
            Query results.
    """

    connection = None


    try:

        connection = get_database_connection()


        cursor = connection.cursor(
            cursor_factory=RealDictCursor
        )


        cursor.execute(
            query,
            parameters
        )


        result = cursor.fetchall()


        cursor.close()


        return result


    except Exception as error:

        log_error(
            f"Fetch query failed: {error}"
        )


        return None


    finally:

        if connection:

            release_database_connection(
                connection
            )



# ==========================================================
# Execute Insert / Update / Delete Queries
# ==========================================================

def execute_query(query, parameters=None):
    """
    Execute INSERT, UPDATE, DELETE queries.

    Args:
        query:
            SQL statement.

        parameters:
            Query parameters.

    Returns:
        bool:
            True if successful.
    """

    connection = None


    try:

        connection = get_database_connection()


        cursor = connection.cursor()


        cursor.execute(
            query,
            parameters
        )


        connection.commit()


        cursor.close()


        return True


    except Exception as error:

        if connection:

            connection.rollback()


        log_error(
            f"Execute query failed: {error}"
        )


        return False


    finally:

        if connection:

            release_database_connection(
                connection
            )



# ==========================================================
# Close Database Pool
# ==========================================================

def close_database_pool():
    """
    Close all PostgreSQL connections.

    Used when server shuts down.
    """

    global database_pool


    try:

        if database_pool:

            database_pool.closeall()


            log_info(
                "Database connection pool closed."
            )


    except Exception as error:

        log_error(
            f"Database shutdown failed: {error}"
        )