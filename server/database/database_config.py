"""
GeoMaka POS Database Configuration

File:
    server/database/database_config.py

Purpose:
    Store PostgreSQL database configuration
    used by the GeoMaka POS Server.

Responsibilities:
    - Store database connection settings.
    - Provide reusable database configuration.
    - Prepare configuration for single and
      multi-terminal installations.

Company:
    GeoMaka Technologies

Note:
    Production credentials should eventually
    be loaded from environment variables.
"""


import os



# ==========================================================
# Database Information
# ==========================================================

# PostgreSQL database name.

DATABASE_NAME = "geomaka_pos"



# PostgreSQL username.

#DATABASE_USER = "pos_admin"
DATABASE_USER = "postgres"


# PostgreSQL password.

# Development value only.
# This will later move to environment configuration.

DATABASE_PASSWORD = "Password@12345"



# PostgreSQL server address.

# Single computer installation:
# localhost

# Multi-terminal installation:
# Server computer IP address

DATABASE_HOST = "localhost"



# PostgreSQL default port.

DATABASE_PORT = 5432



# ==========================================================
# Database Configuration Helper Functions
# ==========================================================

def get_database_configuration():
    """
    Return complete PostgreSQL configuration.

    Returns:
        dict:
            Database connection settings.
    """

    return {
        "database": DATABASE_NAME,
        "user": DATABASE_USER,
        "password": DATABASE_PASSWORD,
        "host": DATABASE_HOST,
        "port": DATABASE_PORT
    }



def get_database_connection_string():
    """
    Create PostgreSQL connection string.

    Returns:
        str:
            PostgreSQL connection URL.
    """

    return (
        f"postgresql://"
        f"{DATABASE_USER}:"
        f"{DATABASE_PASSWORD}@"
        f"{DATABASE_HOST}:"
        f"{DATABASE_PORT}/"
        f"{DATABASE_NAME}"
    )