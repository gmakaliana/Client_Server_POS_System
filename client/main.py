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

    connect_websocket

)


from client.network.request_manager import (

    RequestManager

)





# ==========================================================
# Import GUI
# ==========================================================

from client.gui.login_window import (

    LoginWindow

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
# Initialize WebSocket Network
# ==========================================================

def initialize_network():

    """
    Initialize WebSocket communication.
    """


    print(
        "Connecting to GeoMaka POS Server..."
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
# Start Login Window
# ==========================================================

def start_login():

    """
    Start GeoMaka POS login interface.
    """


    root = tk.Tk()



    connection = RequestManager()



    LoginWindow(

        root,

        connection

    )



    root.mainloop()









# ==========================================================
# Start Application
# ==========================================================

def start_application():

    """
    Main startup sequence.
    """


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