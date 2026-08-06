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
- Start WebSocket communication.
- Start Login GUI.

Company:
GeoMaka Technologies
"""


import os
import sys
import tkinter as tk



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
    get_server_address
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

from client.network.websocket_client import (
    connect_websocket,
    is_websocket_connected
)


from client.network.request_manager import (
    send_request
)



# ==========================================================
# Import Login GUI
# ==========================================================

from client.gui.login_window import (
    open_login_window
)




# ==========================================================
# Connection Wrapper
# ==========================================================

class ClientConnection:
    """
    Bridge between GUI and WebSocket communication.
    """

    def send_request(
        self,
        data
    ):

        return send_request(
            data
        )


    def is_connected(
        self
    ):

        return is_websocket_connected()





# ==========================================================
# Load Client Configuration
# ==========================================================

def load_client_configuration():

    host, port = get_server_address()


    return {

        "client_name":
            CLIENT_NAME,

        "version":
            CLIENT_VERSION,

        "server_host":
            host,

        "server_port":
            port

    }





# ==========================================================
# Initialize Client
# ==========================================================

def initialize_client():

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
# Initialize Network
# ==========================================================

def initialize_network():

    print(
        "Connecting to GeoMaka POS Server..."
    )


    started = connect_websocket()


    if started:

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
# Start Login Window
# ==========================================================

def start_login():

    root = tk.Tk()


    connection = ClientConnection()


    open_login_window(

        root,

        connection

    )


    root.mainloop()





# ==========================================================
# Start Application
# ==========================================================

def start_application():

    configuration = load_client_configuration()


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



    print(
        "Starting Login Window..."
    )


    start_login()





# ==========================================================
# Program Entry Point
# ==========================================================

if __name__ == "__main__":

    start_application()