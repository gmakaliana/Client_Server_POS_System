"""
GeoMaka POS Backup Service

File:
    server/modules/backup/backup_service.py

Purpose:
    Provide database backup management.

Responsibilities:
    - Create PostgreSQL backups.
    - Restore backups.
    - Manage backup files.
    - Maintain backup settings.

Company:
    GeoMaka Technologies
"""


import os

import subprocess

from datetime import datetime


from server.database.db import (
    execute_query,
    fetch_query
)


from server.modules.settings.settings_service import (
    get_settings
)





# ==========================================================
# Get Backup Location
# ==========================================================

def get_backup_location():

    """
    Retrieve configured backup folder.
    """


    settings = get_settings()



    if settings and settings.get(
        "backup_location"
    ):


        return settings[
            "backup_location"
        ]



    return os.path.join(

        os.getcwd(),

        "GeoMaka_POS_Backups"

    )





# ==========================================================
# Create Backup Directory
# ==========================================================

def create_backup_directory():

    """
    Create backup folder if missing.
    """


    folder = get_backup_location()



    if not os.path.exists(folder):


        os.makedirs(folder)



    return folder





# ==========================================================
# Create Database Backup
# ==========================================================

def create_database_backup():

    """
    Create PostgreSQL database backup
    using pg_dump.
    """


    try:


        folder = create_backup_directory()



        filename = (

            "GeoMaka_POS_Backup_"

            +

            datetime.now()
            .strftime(
                "%Y%m%d_%H%M%S"
            )

            +

            ".sql"

        )



        filepath = os.path.join(

            folder,

            filename

        )



        settings = get_settings()



        command = [

            "pg_dump",

            "-U",

            "postgres",

            "-d",

            "geomaka_pos",

            "-f",

            filepath

        ]



        subprocess.run(

            command,

            check=True

        )



        update_last_backup_time()



        return True, filepath



    except Exception as error:


        return False, str(error)





# ==========================================================
# Restore Database Backup
# ==========================================================

def restore_database_backup(

        backup_file

):

    """
    Restore PostgreSQL database.

    WARNING:
        This replaces current data.
    """


    try:


        command = [

            "psql",

            "-U",

            "postgres",

            "-d",

            "geomaka_pos",

            "-f",

            backup_file

        ]



        subprocess.run(

            command,

            check=True

        )



        return True



    except Exception:


        return False





# ==========================================================
# Get Backup Files
# ==========================================================

def get_backup_files():

    """
    Return available backups.
    """


    folder = get_backup_location()



    if not os.path.exists(folder):


        return []



    files = []



    for file in os.listdir(folder):


        if file.endswith(".sql"):


            files.append(file)



    return files





# ==========================================================
# Delete Backup
# ==========================================================

def delete_backup(

        filename

):

    """
    Delete backup file.
    """


    try:


        filepath = os.path.join(

            get_backup_location(),

            filename

        )



        if os.path.exists(filepath):


            os.remove(filepath)


            return True



        return False



    except Exception:


        return False





# ==========================================================
# Keep Backup Limit
# ==========================================================

def clean_old_backups():

    """
    Remove old backups based on
    backup_keep_count setting.
    """


    settings = get_settings()



    keep_count = 10



    if settings:


        keep_count = settings.get(

            "backup_keep_count",

            10

        )



    folder = get_backup_location()



    backups = []


    for file in os.listdir(folder):


        if file.endswith(".sql"):


            path = os.path.join(

                folder,

                file

            )


            backups.append(path)




    backups.sort(

        key=os.path.getmtime,

        reverse=True

    )



    for old_backup in backups[keep_count:]:


        os.remove(old_backup)





# ==========================================================
# Update Last Backup Time
# ==========================================================

def update_last_backup_time():

    """
    Store latest backup timestamp.
    """


    return execute_query(

        """

        UPDATE settings


        SET last_backup_datetime =

        CURRENT_TIMESTAMP



        WHERE setting_id =

        (

            SELECT setting_id

            FROM settings

            LIMIT 1

        )


        """

    )