"""
GeoMaka POS WebSocket Client

File:
client/network/websocket_client.py

Purpose:
Provide real-time communication
between GeoMaka POS Client and Server.

Responsibilities:

- Connect to WebSocket server.
- Maintain connection state.
- Send requests.
- Receive responses.
- Handle connection errors.
- Manage communication threads.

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
# WebSocket Variables
# ==========================================================

websocket_connection = None

CONNECTED = False


connection_lock = threading.Lock()

send_lock = threading.Lock()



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


    print(
        "WebSocket URL updated:",
        WEBSOCKET_URL
    )



# ==========================================================
# Get Current URL
# ==========================================================

def get_current_websocket_url():
    """
    Return current WebSocket URL.
    """

    return WEBSOCKET_URL



# ==========================================================
# Connect WebSocket
# ==========================================================

def connect_websocket():
    """
    Connect client to GeoMaka POS server.
    """

    global websocket_connection
    global CONNECTED



    with connection_lock:


        if CONNECTED:

            return True



        try:


            print(
                "Connecting to:",
                WEBSOCKET_URL
            )



            clear_response_queue()



            websocket_connection = websocket.WebSocketApp(

                WEBSOCKET_URL,

                on_message=
                    default_message_handler,

                on_open=
                    on_open,

                on_close=
                    on_close,

                on_error=
                    on_error

            )



            thread = threading.Thread(

                target=
                    websocket_connection.run_forever,


                kwargs={

                    "ping_interval":20,

                    "ping_timeout":10,

                    "origin":None,

                    "skip_utf8_validation":True

                },


                daemon=True

            )



            thread.start()



            timeout = 10

            start = time.time()



            while not CONNECTED:


                if time.time() - start > timeout:


                    print(
                        "WebSocket connection timeout."
                    )


                    return False



                time.sleep(0.1)




            return True



        except Exception as error:


            print(

                "WebSocket connection error:",

                error

            )


            return False



# ==========================================================
# Connection Open
# ==========================================================

def on_open(ws):
    """
    Called when connection succeeds.
    """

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
    Receive server response.
    """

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

                "success":False,

                "status":
                    "failed",

                "message":
                    str(error)

            }

        )



# ==========================================================
# WebSocket Error
# ==========================================================

def on_error(
    ws,
    error
):
    """
    Handle WebSocket errors.
    """


    print(

        "WebSocket error:",

        error

    )



# ==========================================================
# Connection Closed
# ==========================================================

def on_close(
    ws,
    code,
    message
):
    """
    Handle connection close.
    """

    global CONNECTED


    CONNECTED = False



    print(

        "WebSocket disconnected.",

        code,

        message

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


    if (

        not websocket_connection

        or

        not CONNECTED

    ):


        return {


            "success":False,

            "status":
                "failed",

            "message":
                "WebSocket not connected."

        }




    try:


        with send_lock:


            websocket_connection.send(

                json.dumps(
                    data
                )

            )




        response = response_queue.get(

            timeout=timeout

        )



        return response



    except queue.Empty:


        return {


            "success":False,

            "status":
                "timeout",

            "message":
                "Server timeout."

        }




    except Exception as error:


        return {


            "success":False,

            "status":
                "failed",

            "message":
                str(error)

        }



# ==========================================================
# Send Without Waiting
# ==========================================================

def send_message(
    data
):
    """
    Send message without response.
    """


    if (

        not websocket_connection

        or

        not CONNECTED

    ):

        return False




    try:


        with send_lock:


            websocket_connection.send(

                json.dumps(
                    data
                )

            )



        return True



    except Exception as error:


        print(

            "Send message error:",

            error

        )


        return False



# ==========================================================
# Disconnect
# ==========================================================

def disconnect_websocket():
    """
    Close WebSocket connection.
    """


    global websocket_connection
    global CONNECTED



    try:


        if websocket_connection:


            websocket_connection.close()



    except Exception as error:


        print(

            "Disconnect error:",

            error

        )



    websocket_connection = None


    CONNECTED = False



    clear_response_queue()



# ==========================================================
# Clear Response Queue
# ==========================================================

def clear_response_queue():
    """
    Remove old responses.
    """


    while not response_queue.empty():


        try:


            response_queue.get_nowait()



        except queue.Empty:


            break



# ==========================================================
# Check Connection Status
# ==========================================================

def is_websocket_connected():
    """
    Return connection status.
    """

    return CONNECTED