"""
GeoMaka POS Server Configuration

File:
    server/config.py

Purpose:
    Central configuration file for the GeoMaka POS server.

Responsibilities:
    - Store server information.
    - Store server network settings.
    - Store application version.
    - Provide reusable configuration values
      to other server modules.

Company:
    GeoMaka Technologies

Note:
    Database configuration is handled separately in:
    server/database/database_config.py
"""


import os


# ==========================================================
# Application Information
# ==========================================================

# Name of the POS server application.
SERVER_NAME = "GeoMaka POS Server"


# Company name that owns and develops the software.
COMPANY_NAME = "GeoMaka Technologies"


# Current application version.
# This will change when releasing new versions.
SERVER_VERSION = "1.0.0"



# ==========================================================
# Server Network Configuration
# ==========================================================

# Host address.

# 0.0.0.0 means:
# "Accept connections from any computer on the network."

# This is required for multi-terminal installation.
SERVER_HOST = "0.0.0.0"



# Server communication port.
# Clients will connect through this port.

SERVER_PORT = 8000



# ==========================================================
# Development Configuration
# ==========================================================

# Debug mode.

# True:
# - Shows detailed development errors.
# - Useful during coding.

# False:
# - Used for production.

DEBUG_MODE = True



# ==========================================================
# Directory Configuration
# ==========================================================

# Current server directory.

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)



# Server logs directory.

LOG_DIRECTORY = os.path.join(
    BASE_DIR,
    "logs"
)



# ==========================================================
# Configuration Helper Functions
# ==========================================================

def get_server_information():
    """
    Return basic server information.

    Returns:
        dict:
            Contains company, server name, and version.
    """

    return {
        "company": COMPANY_NAME,
        "server_name": SERVER_NAME,
        "version": SERVER_VERSION
    }



def get_server_address():
    """
    Return server network address.

    Returns:
        tuple:
            Host and port.
    """

    return (
        SERVER_HOST,
        SERVER_PORT
    )