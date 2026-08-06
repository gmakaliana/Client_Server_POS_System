"""
GeoMaka POS WebSocket Client

File:
    client/network/websocket_client.py

Purpose:
    Provide real-time communication
    between GeoMaka POS Client and Server.

Responsibilities:
    - Connect to WebSocket server.
    - Send requests.
    - Receive server responses.
    - Manage WebSocket connection.

Company:
    GeoMaka Technologies
"""


import websocket
import json
import threading
import queue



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
# Response Queue
# ==========================================================

response_queue = queue.Queue()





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
    """


    global WEBSOCKET_URL


    WEBSOCKET_URL = (

        f"ws://{host}:{port}/ws"

    )





# ==========================================================
# Get Current WebSocket URL
# ==========================================================

def get_current_websocket_url():

    return WEBSOCKET_URL





# ==========================================================
# Connect WebSocket
# ==========================================================

def connect_websocket(
        on_message=None
):

    """
    Connect to GeoMaka POS WebSocket Server.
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
# WebSocket Open
# ==========================================================

def on_open(ws):

    global CONNECTED


    CONNECTED = True


    print(
        "WebSocket connected."
    )





# ==========================================================
# Receive Messages
# ==========================================================

def default_message_handler(
        ws,
        message
):

    """
    Handle incoming server responses.
    """


    try:


        data = json.loads(
            message
        )


        response_queue.put(
            data
        )


        print(
            "Server Response:",
            data
        )



    except Exception:


        response_queue.put(

            {

                "status":
                    "error",

                "message":
                    message

            }

        )





# ==========================================================
# WebSocket Error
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
# WebSocket Close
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
# Send Request
# ==========================================================

def send_request(
        data,
        timeout=10
):

    """
    Send request and wait for response.

    Returns:
        dict
    """


    if not ws or not CONNECTED:


        return {


            "status":
                "error",


            "message":
                "WebSocket not connected."

        }



    try:


        ws.send(

            json.dumps(data)

        )



        response = response_queue.get(

            timeout=timeout

        )



        return response



    except queue.Empty:


        return {


            "status":
                "error",


            "message":
                "Server response timeout."

        }



    except Exception as error:


        return {


            "status":
                "error",


            "message":
                str(error)

        }





# ==========================================================
# Send Message
# ==========================================================

def send_message(data):

    """
    Send message without waiting.
    """


    if not ws or not CONNECTED:

        return False



    try:


        ws.send(

            json.dumps(data)

        )


        return True



    except Exception as error:


        print(
            "WebSocket send failed:",
            error
        )


        return False





# ==========================================================
# Disconnect
# ==========================================================

def disconnect_websocket():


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

    return CONNECTED