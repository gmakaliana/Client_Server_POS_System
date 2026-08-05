"""
GeoMaka POS Client Application

File:
    client/main.py

Purpose:
    Main entry point for GeoMaka POS Client.

Responsibilities:
    - Start client application.
    - Load client configuration.
    - Prepare client environment.
    - Test server connection.
    - Start WebSocket communication.
    - Initialize GUI later.

Company:
    GeoMaka Technologies
"""


import os

import sys





# ==========================================================
# Add Project Root To Python Path
# ==========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


if BASE_DIR not in sys.path:

    sys.path.append(
        BASE_DIR
    )





# ==========================================================
# Import Configuration
# ==========================================================

from client.config import (

    CLIENT_NAME,

    CLIENT_VERSION,

    get_server_address,

    get_client_information

)





# ==========================================================
# Import Utilities
# ==========================================================

from client.utils.app_paths import (

    initialize_client_directories

)





# ==========================================================
# Import Network
# ==========================================================

from client.network.connection import (

    connect_to_server

)



from client.network.websocket_client import (

    connect_websocket

)





# ==========================================================
# Load Client Configuration
# ==========================================================

def load_client_configuration():

    """
    Load client configuration.

    Returns:
        dict
    """


    host, port = get_server_address()



    configuration = {


        "client_name":

            CLIENT_NAME,


        "version":

            CLIENT_VERSION,


        "server_host":

            host,


        "server_port":

            port


    }



    return configuration





# ==========================================================
# Initialize Client
# ==========================================================

def initialize_client():

    """
    Prepare client environment.
    """


    print()

    print(
        "=" * 50
    )

    print(
        CLIENT_NAME
    )

    print(
        "Version:",
        CLIENT_VERSION
    )

    print(
        "=" * 50
    )



    initialize_client_directories()



    print(
        "Client folders initialized."
    )





# ==========================================================
# Connect To Server
# ==========================================================

def initialize_network():

    """
    Initialize client networking.

    Includes:

        - HTTP connection test.
        - WebSocket connection.

    """


    print(
        "Testing GeoMaka POS Server connection..."
    )



    if not connect_to_server():


        print(
            "Server connection failed."
        )


        return False




    print(
        "HTTP Server connection successful."
    )



    websocket_started = connect_websocket()



    if websocket_started:


        print(
            "WebSocket connection started."
        )


    else:


        print(
            "WebSocket connection failed."
        )


        return False



    return True





# ==========================================================
# Start Application
# ==========================================================

def start_application():

    """
    Main startup sequence.
    """


    configuration = (
        load_client_configuration()
    )



    initialize_client()



    print(
        "Configuration:"
    )

    print(
        configuration
    )



    if not initialize_network():


        print(
            "GeoMaka POS Client stopped."
        )


        return




    # ======================================================
    # LOGIN WINDOW WILL START HERE
    # ======================================================


    print(
        "Login window will start here."
    )





# ==========================================================
# Program Entry Point
# ==========================================================

if __name__ == "__main__":


    start_application()