"""
GeoMaka POS Client Connection Manager

File:
    client/network/connection.py

Purpose:
    Manage client connection status
    with GeoMaka POS Server.

Responsibilities:
    - Test server availability.
    - Store connection state.
    - Provide connection status.
    - Handle connection changes.

Company:
    GeoMaka Technologies
"""


from client.network.api_client import (
    test_connection
)



# ==========================================================
# Connection State
# ==========================================================

SERVER_CONNECTED = False





# ==========================================================
# Connect To Server
# ==========================================================

def connect_to_server():
    """
    Test connection with GeoMaka POS Server.

    Returns:
        bool:
            True if connection successful.
    """

    global SERVER_CONNECTED


    SERVER_CONNECTED = test_connection()


    return SERVER_CONNECTED





# ==========================================================
# Disconnect Server
# ==========================================================

def disconnect_server():
    """
    Mark server as disconnected.

    Used when:
        - Application closes.
        - Server becomes unavailable.

    Returns:
        None
    """

    global SERVER_CONNECTED


    SERVER_CONNECTED = False





# ==========================================================
# Check Connection Status
# ==========================================================

def is_server_connected():
    """
    Return current connection status.

    Returns:
        bool
    """

    return SERVER_CONNECTED





# ==========================================================
# Refresh Connection
# ==========================================================

def refresh_connection():
    """
    Re-check server availability.

    Used by:
        - Dashboard.
        - Background monitoring.

    Returns:
        bool
    """

    return connect_to_server()