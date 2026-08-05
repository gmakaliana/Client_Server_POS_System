"""
GeoMaka POS WebSocket Client

File:
    client/network/websocket_client.py

Purpose:
    Provide real-time communication
    between GeoMaka POS Client and Server.

Responsibilities:
    - Connect to WebSocket server.
    - Send real-time messages.
    - Receive server events.
    - Manage WebSocket connection.

Company:
    GeoMaka Technologies
"""


import websocket
import json
import threading



# ==========================================================
# Import Client Configuration
# ==========================================================

from client.config import (
    get_websocket_url
)





# ==========================================================
# WebSocket Object
# ==========================================================

ws = None



CONNECTED = False



connection_lock = threading.Lock()





# ==========================================================
# Current WebSocket URL
# ==========================================================

WEBSOCKET_URL = get_websocket_url()





# ==========================================================
# Update WebSocket Server Address
# ==========================================================

def set_websocket_address(
        host,
        port=8000
):
    """
    Update WebSocket server address.

    Used for:

        - Multi-terminal installation.
        - Manual server IP configuration.

    Example:

        set_websocket_address(
            "192.168.1.10",
            8000
        )

    """


    global WEBSOCKET_URL


    WEBSOCKET_URL = (

        f"ws://{host}:{port}/ws"

    )





# ==========================================================
# Get WebSocket URL
# ==========================================================

def get_current_websocket_url():

    """
    Return current WebSocket address.

    Returns:
        str
    """


    return WEBSOCKET_URL





# ==========================================================
# Connect WebSocket
# ==========================================================

def connect_websocket(
        on_message=None
):
    """
    Connect to GeoMaka POS WebSocket Server.

    Args:

        on_message:
            Callback function for
            incoming server events.


    Returns:

        bool:
            Connection started successfully.

    """


    global ws
    global CONNECTED



    with connection_lock:


        if CONNECTED:

            return True



        try:


            ws = websocket.WebSocketApp(

                WEBSOCKET_URL,

                on_message=(

                    on_message
                    if on_message
                    else default_message_handler

                ),

                on_open=on_open,

                on_close=on_close,

                on_error=on_error

            )



            thread = threading.Thread(

                target=ws.run_forever,

                daemon=True

            )


            thread.start()



            return True



        except Exception as error:


            print(
                "WebSocket connection failed:",
                error
            )


            return False





# ==========================================================
# WebSocket Open Event
# ==========================================================

def on_open(ws):

    global CONNECTED


    CONNECTED = True


    print(
        "WebSocket connected."
    )





# ==========================================================
# Receive Message
# ==========================================================

def default_message_handler(
        ws,
        message
):

    """
    Default incoming message handler.

    Later connects to:

        shared/events.py

    """


    try:


        data = json.loads(
            message
        )


        print(
            "Server Event:",
            data
        )



    except Exception:


        print(
            "Server Message:",
            message
        )





# ==========================================================
# WebSocket Error Event
# ==========================================================

def on_error(
        ws,
        error
):


    print(
        "WebSocket Error:",
        error
    )





# ==========================================================
# WebSocket Close Event
# ==========================================================

def on_close(
        ws,
        close_status_code,
        close_msg
):

    global CONNECTED


    CONNECTED = False



    print(
        "WebSocket disconnected."
    )





# ==========================================================
# Send Message
# ==========================================================

def send_message(data):
    """
    Send data to server.

    Args:

        data:
            Dictionary message.


    Returns:

        bool

    """


    global ws



    if not ws or not CONNECTED:

        return False



    try:


        ws.send(

            json.dumps(
                data
            )

        )


        return True



    except Exception as error:


        print(
            "WebSocket send failed:",
            error
        )


        return False





# ==========================================================
# Disconnect WebSocket
# ==========================================================

def disconnect_websocket():

    """
    Close WebSocket connection.
    """


    global ws
    global CONNECTED



    try:


        if ws:

            ws.close()



    except Exception:


        pass



    CONNECTED = False





# ==========================================================
# Connection Status
# ==========================================================

def is_websocket_connected():

    """
    Check WebSocket status.

    Returns:

        bool

    """


    return CONNECTED