"""
GeoMaka POS Backup API

File:
    server/api/backup_api.py

Purpose:
    Handle backup and restore requests
    from GeoMaka POS clients.

Responsibilities:
    - Validate backup permissions.
    - Validate restore permissions.
    - Provide backup status.
    - Prepare backup responses.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_manage_settings
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Get Backup Settings API
# ==========================================================

def get_backup_settings_api(
        current_user
):
    """
    Retrieve backup configuration.
    """

    try:


        if not can_manage_settings(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        settings = fetch_query(

            """

            SELECT

                automatic_backup_enabled,

                backup_location,

                backup_keep_count,

                last_backup_datetime


            FROM settings


            LIMIT 1


            """

        )



        if not settings:


            return failed_response(

                "Backup settings not found."

            )



        return success_response(

            settings[0],

            "Backup settings loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Create Manual Backup Permission API
# ==========================================================

def create_backup_api(
        current_user
):
    """
    Validate manual backup permission.

    Actual backup creation handled by:

        server/modules/backup/backup_service.py
    """



    if not can_manage_settings(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )





# ==========================================================
# Restore Backup Permission API
# ==========================================================

def restore_backup_api(
        current_user
):
    """
    Validate restore permission.

    Restore is a sensitive operation.
    """



    if not can_manage_settings(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )





# ==========================================================
# Backup History API
# ==========================================================

def get_backup_history_api(
        current_user
):
    """
    Retrieve backup history.

    Future implementation:
        backup_logs table
    """

    try:


        if not can_manage_settings(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        return success_response(

            [],

            "No backup history available."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Update Backup Settings Permission API
# ==========================================================

def update_backup_settings_api(
        current_user
):
    """
    Validate backup configuration changes.
    """



    if not can_manage_settings(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )