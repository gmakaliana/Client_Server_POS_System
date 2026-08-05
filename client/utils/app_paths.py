"""
GeoMaka POS Client Application Paths

File:
    client/utils/app_paths.py

Purpose:
    Manage GeoMaka POS Client external
    application directories.

Responsibilities:
    - Create required client folders.
    - Provide folder locations.
    - Separate application files from data files.

Company:
    GeoMaka Technologies
"""


import os



# ==========================================================
# Application Information
# ==========================================================

APPLICATION_NAME = "GeoMaka POS"



# ==========================================================
# Base Installation Directory
# ==========================================================

def get_application_directory():

    """
    Return GeoMaka POS installation directory.

    Production example:

        C:\\GeoMaka POS

    Development example:

        Project folder
    """


    return os.path.join(

        os.environ.get(
            "PROGRAMDATA",
            os.getcwd()
        ),

        APPLICATION_NAME

    )





# ==========================================================
# Data Directory
# ==========================================================

def get_data_directory():

    """
    Return client data directory.

    Stores:

    - Client configuration
    - Local temporary data
    - Cache files

    """


    return os.path.join(

        get_application_directory(),

        "Data"

    )





# ==========================================================
# Logs Directory
# ==========================================================

def get_logs_directory():

    """
    Return client logs location.
    """


    return os.path.join(

        get_application_directory(),

        "Logs"

    )





# ==========================================================
# Reports Directory
# ==========================================================

def get_reports_directory():

    """
    Return generated reports location.
    """


    return os.path.join(

        get_application_directory(),

        "Reports"

    )





# ==========================================================
# Backup Directory
# ==========================================================

def get_backup_directory():

    """
    Return client backup directory.

    Mainly used in:
        - Single computer installation.
        - Local exports.
    """


    return os.path.join(

        get_application_directory(),

        "Backups"

    )





# ==========================================================
# Temporary Files Directory
# ==========================================================

def get_temp_directory():

    """
    Return temporary working directory.
    """


    return os.path.join(

        get_application_directory(),

        "Temp"

    )





# ==========================================================
# Create Required Directories
# ==========================================================

def initialize_client_directories():

    """
    Create all required GeoMaka POS
    client directories.

    Returns:
        True
    """


    directories = [

        get_application_directory(),

        get_data_directory(),

        get_logs_directory(),

        get_reports_directory(),

        get_backup_directory(),

        get_temp_directory()

    ]



    for directory in directories:


        os.makedirs(

            directory,

            exist_ok=True

        )



    return True





# ==========================================================
# Return All Client Paths
# ==========================================================

def get_all_paths():

    """
    Return all GeoMaka POS client paths.

    Useful for:
        - Debugging.
        - Installer.
        - Configuration screens.
    """


    return {


        "application":

            get_application_directory(),


        "data":

            get_data_directory(),


        "logs":

            get_logs_directory(),


        "reports":

            get_reports_directory(),


        "backups":

            get_backup_directory(),


        "temp":

            get_temp_directory()

    }
