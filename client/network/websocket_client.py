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
# WebSocket Configuration
# ==========================================================

SERVER_HOST = "127.0.0.1"

SERVER_PORT = 8000


WEBSOCKET_URL = (
    f"ws://{SERVER_HOST}:{SERVER_PORT}/ws"
)





# ==========================================================
# WebSocket Object
# ==========================================================

ws = None



CONNECTED = False





# ==========================================================
# Update Server Address
# ==========================================================

def set_websocket_address(
        host,
        port=8000
):
    """
    Update WebSocket server address.

    Used for:
        Multi-terminal installation.
    """

    global WEBSOCKET_URL


    WEBSOCKET_URL = (
        f"ws://{host}:{port}/ws"
    )





# ==========================================================
# Connect WebSocket
# ==========================================================

def connect_websocket(
        on_message=None
):
    """
    Connect to GeoMaka POS WebSocket server.

    Args:
        on_message:
            Function called when a message
            arrives from server.

    Returns:
        bool
    """

    global ws
    global CONNECTED



    try:


        ws = websocket.WebSocketApp(

            WEBSOCKET_URL,

            on_message=on_message,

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



    except Exception:


        return False





# ==========================================================
# WebSocket Open Event
# ==========================================================

def on_open(ws):

    global CONNECTED


    CONNECTED = True





# ==========================================================
# WebSocket Message Event
# ==========================================================

def on_message(
        ws,
        message
):

    """
    Receive messages from server.

    Default behavior:
        Print received event.

    Later this will connect to:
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


    except:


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





# ==========================================================
# Send WebSocket Message
# ==========================================================

def send_message(data):
    """
    Send real-time message.

    Args:
        data (dict)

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



    except:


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



    if ws:


        ws.close()



    CONNECTED = False





# ==========================================================
# Connection Status
# ==========================================================

def is_websocket_connected():

    return CONNECTED