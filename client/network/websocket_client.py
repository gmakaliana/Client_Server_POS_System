"""
GeoMaka POS WebSocket Client

File:
client/network/websocket_client.py

Purpose:
Provide real-time communication
between GeoMaka POS Client and Server.

Responsibilities:

- Connect to WebSocket server.
- Send actions.
- Receive responses.
- Manage connection state.

Company:
GeoMaka Technologies
"""


import websocket
import json
import threading
import queue
import time


from client.config import (
    get_websocket_url
)



# ==========================================================
# WebSocket Object
# ==========================================================

websocket_connection = None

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
# Update Server Address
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
# Get Current URL
# ==========================================================

def get_current_websocket_url():

    return WEBSOCKET_URL



# ==========================================================
# Connect WebSocket
# ==========================================================

def connect_websocket():

    """
    Start WebSocket connection.
    """


    global websocket_connection


    with connection_lock:


        if CONNECTED:

            return True



        try:


            websocket_connection = websocket.WebSocketApp(

                WEBSOCKET_URL,

                on_message=default_message_handler,

                on_open=on_open,

                on_close=on_close,

                on_error=on_error

            )


            thread = threading.Thread(

                target=websocket_connection.run_forever,

                daemon=True

            )


            thread.start()



            # Wait for connection

            timeout = 5

            start = time.time()



            while not CONNECTED:


                if time.time() - start > timeout:

                    return False


                time.sleep(0.1)



            return True



        except Exception as error:


            print(
                "Connection error:",
                error
            )


            return False



# ==========================================================
# Connection Open
# ==========================================================

def on_open(ws):

    global CONNECTED


    CONNECTED = True


    print(
        "WebSocket connected."
    )



# ==========================================================
# Receive Response
# ==========================================================

def default_message_handler(
        ws,
        message
):

    try:


        data = json.loads(
            message
        )


        response_queue.put(
            data
        )


    except Exception as error:


        response_queue.put(

            {

                "success": False,

                "message": str(error)

            }

        )



# ==========================================================
# Error
# ==========================================================

def on_error(
        ws,
        error
):

    print(
        "WebSocket error:",
        error
    )



# ==========================================================
# Close
# ==========================================================

def on_close(
        ws,
        code,
        message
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
    """


    if not websocket_connection or not CONNECTED:


        return {


            "success": False,

            "message":
                "WebSocket not connected."

        }



    try:


        websocket_connection.send(

            json.dumps(data)

        )


        response = response_queue.get(

            timeout=timeout

        )


        return response



    except queue.Empty:


        return {


            "success": False,

            "message":
                "Server timeout."

        }



    except Exception as error:


        return {


            "success": False,

            "message": str(error)

        }



# ==========================================================
# Send Without Waiting
# ==========================================================

def send_message(data):


    if not websocket_connection or not CONNECTED:

        return False



    try:


        websocket_connection.send(

            json.dumps(data)

        )


        return True



    except Exception:


        return False



# ==========================================================
# Disconnect
# ==========================================================

def disconnect_websocket():


    global websocket_connection
    global CONNECTED


    try:


        if websocket_connection:

            websocket_connection.close()


    except Exception:

        pass



    CONNECTED = False



# ==========================================================
# Check Status
# ==========================================================

def is_websocket_connected():

    return CONNECTED