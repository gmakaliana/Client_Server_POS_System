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
    - Provide connection information.
    - Handle connection changes.

Company:
    GeoMaka Technologies
"""



from datetime import datetime



from client.network.api_client import (
    test_connection
)





# ==========================================================
# Connection State
# ==========================================================

SERVER_CONNECTED = False


LAST_CONNECTION_CHECK = None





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
    global LAST_CONNECTION_CHECK



    SERVER_CONNECTED = test_connection()



    LAST_CONNECTION_CHECK = datetime.now()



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
# Get Last Connection Check
# ==========================================================

def get_last_connection_check():

    """
    Return last connection check time.

    Returns:

        datetime or None
    """


    return LAST_CONNECTION_CHECK





# ==========================================================
# Get Connection Information
# ==========================================================

def get_connection_information():

    """
    Return complete connection status.

    Used by:

        - Dashboard.
        - System information window.

    Returns:

        dict
    """


    return {


        "connected":

            SERVER_CONNECTED,


        "last_checked":

            LAST_CONNECTION_CHECK


    }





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