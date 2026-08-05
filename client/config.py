"""
GeoMaka POS Client Configuration

File:
    client/config.py

Purpose:
    Central configuration file for
    GeoMaka POS Client.

Responsibilities:
    - Store client information.
    - Store server connection details.
    - Store installation mode.
    - Provide reusable configuration values.

Company:
    GeoMaka Technologies
"""



# ==========================================================
# Client Information
# ==========================================================

CLIENT_NAME = "GeoMaka POS Client"


CLIENT_VERSION = "1.0.0"





# ==========================================================
# Installation Configuration
# ==========================================================

"""
Installation types:

SINGLE:
    Server and client installed
    on the same computer.

CLIENT:
    This computer connects to
    another GeoMaka POS Server.

"""

INSTALLATION_MODE = "SINGLE"





# ==========================================================
# Server Connection Configuration
# ==========================================================

"""
Default server settings.

Single computer:

127.0.0.1

Multi-terminal example:

192.168.1.10

"""

SERVER_HOST = "127.0.0.1"


SERVER_PORT = 8000





# ==========================================================
# Network Timeout Configuration
# ==========================================================

# HTTP API requests timeout.

REQUEST_TIMEOUT = 10



# Connection test timeout.

CONNECTION_TIMEOUT = 5





# ==========================================================
# WebSocket Configuration
# ==========================================================

WEBSOCKET_PATH = "/ws"





# ==========================================================
# Client Behavior
# ==========================================================

# Enable detailed client messages.

DEBUG_MODE = True





# ==========================================================
# Configuration Helper Functions
# ==========================================================

def get_server_address():
    """
    Return server connection details.

    Returns:
        tuple:
            host and port
    """

    return (

        SERVER_HOST,

        SERVER_PORT

    )





def get_api_url():
    """
    Return HTTP API base URL.
    """

    return (

        f"http://{SERVER_HOST}:{SERVER_PORT}"

    )





def get_websocket_url():
    """
    Return WebSocket URL.
    """

    return (

        f"ws://{SERVER_HOST}:{SERVER_PORT}"
        f"{WEBSOCKET_PATH}"

    )





def get_client_information():
    """
    Return client information.
    """

    return {

        "client_name":
            CLIENT_NAME,

        "version":
            CLIENT_VERSION,

        "installation_mode":
            INSTALLATION_MODE

    }