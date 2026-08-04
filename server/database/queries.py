"""
GeoMaka POS Database Queries

File:
    server/database/queries.py

Purpose:
    Provide reusable PostgreSQL query functions
    for GeoMaka POS Server.

Responsibilities:
    - Execute common database operations.
    - Reduce duplicated SQL code.
    - Provide reusable database helpers.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    fetch_query,
    execute_query
)



# ==========================================================
# Fetch One Record
# ==========================================================

def fetch_one(query, parameters=None):
    """
    Execute query and return one record.

    Args:
        query:
            SQL query.

        parameters:
            Query parameters.

    Returns:
        dict or None
    """

    result = fetch_query(
        query,
        parameters
    )


    if result:

        return result[0]


    return None



# ==========================================================
# Fetch Multiple Records
# ==========================================================

def fetch_all(query, parameters=None):
    """
    Execute query and return all records.

    Args:
        query:
            SQL query.

        parameters:
            Query parameters.

    Returns:
        list
    """

    return fetch_query(
        query,
        parameters
    )



# ==========================================================
# Insert Record
# ==========================================================

def insert_record(query, parameters=None):
    """
    Insert data into database.

    Args:
        query:
            INSERT SQL query.

        parameters:
            Insert values.

    Returns:
        bool
    """

    return execute_query(
        query,
        parameters
    )



# ==========================================================
# Update Record
# ==========================================================

def update_record(query, parameters=None):
    """
    Update database record.

    Args:
        query:
            UPDATE SQL query.

        parameters:
            Update values.

    Returns:
        bool
    """

    return execute_query(
        query,
        parameters
    )



# ==========================================================
# Delete Record
# ==========================================================

def delete_record(query, parameters=None):
    """
    Delete database record.

    Args:
        query:
            DELETE SQL query.

        parameters:
            Delete conditions.

    Returns:
        bool
    """

    return execute_query(
        query,
        parameters
    )



# ==========================================================
# Check Record Exists
# ==========================================================

def record_exists(
        table,
        column,
        value
):
    """
    Check if a record exists.

    Example:

        record_exists(
            "users",
            "username",
            "admin"
        )

    Args:
        table:
            Database table name.

        column:
            Column name.

        value:
            Value to search.

    Returns:
        bool
    """

    query = f"""

        SELECT 1

        FROM {table}

        WHERE {column} = %s

        LIMIT 1

    """


    result = fetch_one(
        query,
        (
            value,
        )
    )


    return result is not None



# ==========================================================
# Count Records
# ==========================================================

def count_records(table):
    """
    Count records in a table.

    Args:
        table:
            Table name.

    Returns:
        integer
    """


    query = f"""

        SELECT COUNT(*)
        AS total

        FROM {table}

    """


    result = fetch_one(
        query
    )


    if result:

        return result["total"]


    return 0



# ==========================================================
# Get Last Inserted ID
# ==========================================================

def fetch_last_id(
        table,
        id_column
):
    """
    Get latest inserted ID.

    Args:
        table:
            Table name.

        id_column:
            Primary key column.

    Returns:
        integer or None
    """


    query = f"""

        SELECT {id_column}

        FROM {table}

        ORDER BY {id_column} DESC

        LIMIT 1

    """


    result = fetch_one(
        query
    )


    if result:

        return result[id_column]


    return None