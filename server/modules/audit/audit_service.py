"""
GeoMaka POS Audit Service

File:
    server/modules/audit/audit_service.py

Purpose:
    Manage system audit logs.

Responsibilities:
    - Create audit records.
    - Retrieve audit history.
    - Filter logs.
    - Delete old audit records.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    execute_query,
    fetch_query
)





# ==========================================================
# Create Audit Log
# ==========================================================

def create_audit_log(

        user_id,

        username,

        role,

        module,

        action,

        description=None

):

    """
    Save user activity into audit_logs table.


    Example:

        User adds a product.

        module:
            Products

        action:
            CREATE

    """


    return execute_query(

        """

        INSERT INTO audit_logs

        (

            user_id,

            username,

            role,

            module,

            action,

            description

        )


        VALUES

        (%s,%s,%s,%s,%s,%s)


        """,

        (

            user_id,

            username,

            role,

            module,

            action,

            description

        )

    )





# ==========================================================
# Get All Audit Logs
# ==========================================================

def get_all_audit_logs():

    """
    Return complete audit history.
    """


    return fetch_query(

        """

        SELECT *

        FROM audit_logs

        ORDER BY

        log_datetime DESC


        """

    )





# ==========================================================
# Get User Audit History
# ==========================================================

def get_user_audit_logs(

        user_id

):

    """
    Return actions performed
    by a specific user.
    """


    return fetch_query(

        """

        SELECT *

        FROM audit_logs


        WHERE user_id = %s


        ORDER BY

        log_datetime DESC


        """,

        (

            user_id,

        )

    )





# ==========================================================
# Get Module Audit History
# ==========================================================

def get_module_audit_logs(

        module

):

    """
    Return logs for a specific module.

    Example:

        Products

        Sales

        Users

    """


    return fetch_query(

        """

        SELECT *

        FROM audit_logs


        WHERE module = %s


        ORDER BY

        log_datetime DESC


        """,

        (

            module,

        )

    )





# ==========================================================
# Search Audit Logs
# ==========================================================

def search_audit_logs(

        keyword

):

    """
    Search audit logs.

    Searches:

        username

        module

        action

        description

    """


    search_value = (

        "%"

        +

        keyword

        +

        "%"

    )



    return fetch_query(

        """

        SELECT *

        FROM audit_logs


        WHERE

        username ILIKE %s

        OR module ILIKE %s

        OR action ILIKE %s

        OR description ILIKE %s


        ORDER BY

        log_datetime DESC


        """,

        (

            search_value,

            search_value,

            search_value,

            search_value

        )

    )





# ==========================================================
# Delete Old Audit Logs
# ==========================================================

def delete_old_audit_logs(

        days

):

    """
    Remove audit logs older than
    specified number of days.


    Example:

        delete_old_audit_logs(365)

    removes logs older than 1 year.

    """


    return execute_query(

        """

        DELETE FROM audit_logs


        WHERE log_datetime <

        CURRENT_TIMESTAMP -

        (%s * INTERVAL '1 day')


        """,

        (

            days,

        )

    )





# ==========================================================
# Count Audit Logs
# ==========================================================

def count_audit_logs():

    """
    Return total number of logs.
    """


    result = fetch_query(

        """

        SELECT COUNT(*) AS total

        FROM audit_logs


        """

    )



    if result:


        return result[0]["total"]



    return 0