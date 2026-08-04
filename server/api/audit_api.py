"""
GeoMaka POS Audit API

File:
    server/api/audit_api.py

Purpose:
    Handle audit log requests
    from GeoMaka POS clients.

Responsibilities:
    - Retrieve audit logs.
    - Search audit logs.
    - Validate audit permissions.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_view_audit_logs
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Get All Audit Logs API
# ==========================================================

def get_audit_logs_api(
        current_user
):
    """
    Retrieve all audit records.
    """

    try:


        if not can_view_audit_logs(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        logs = fetch_query(

            """

            SELECT

                audit_id,

                user_id,

                username,

                role,

                module,

                action,

                description,

                log_datetime


            FROM audit_logs


            ORDER BY log_datetime DESC


            """

        )



        return success_response(

            logs,

            "Audit logs loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get Audit Log By ID API
# ==========================================================

def get_audit_log_api(
        audit_id
):
    """
    Retrieve one audit record.
    """

    try:


        logs = fetch_query(

            """

            SELECT

                audit_id,

                user_id,

                username,

                role,

                module,

                action,

                description,

                log_datetime


            FROM audit_logs


            WHERE audit_id=%s


            """,

            (

                audit_id,

            )

        )



        if not logs:


            return failed_response(

                "Audit record not found."

            )



        return success_response(

            logs[0]

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Search Audit Logs API
# ==========================================================

def search_audit_logs_api(
        current_user,
        keyword
):
    """
    Search audit logs.
    """

    try:


        if not can_view_audit_logs(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        logs = fetch_query(

            """

            SELECT

                audit_id,

                username,

                role,

                module,

                action,

                description,

                log_datetime


            FROM audit_logs


            WHERE

                username ILIKE %s


            OR

                module ILIKE %s


            OR

                action ILIKE %s


            OR

                description ILIKE %s



            ORDER BY log_datetime DESC


            """,

            (

                f"%{keyword}%",

                f"%{keyword}%",

                f"%{keyword}%",

                f"%{keyword}%"

            )

        )



        return success_response(

            logs,

            "Search completed."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Filter Audit Logs By Module API
# ==========================================================

def get_audit_logs_by_module_api(
        current_user,
        module
):
    """
    Retrieve logs for a specific module.
    """

    try:


        if not can_view_audit_logs(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        logs = fetch_query(

            """

            SELECT

                audit_id,

                username,

                role,

                module,

                action,

                description,

                log_datetime


            FROM audit_logs


            WHERE module=%s


            ORDER BY log_datetime DESC


            """,

            (

                module,

            )

        )



        return success_response(

            logs,

            "Audit logs loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )