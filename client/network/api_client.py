"""
GeoMaka POS API Client

File:
    client/network/api_client.py

Purpose:
    Provide HTTP communication between
    GeoMaka POS Client and Server.

Responsibilities:
    - Send API requests to server.
    - Receive server responses.
    - Handle connection failures.
    - Manage server address dynamically.

Company:
    GeoMaka Technologies
"""


import requests



# ==========================================================
# Import Client Configuration
# ==========================================================

from client.config import (

    get_api_url,

    SERVER_PORT,

    REQUEST_TIMEOUT,

    CONNECTION_TIMEOUT

)





# ==========================================================
# Current Server URL
# ==========================================================

BASE_URL = get_api_url()





# ==========================================================
# Update Server Address
# ==========================================================

def set_server_address(
        host,
        port=SERVER_PORT
):
    """
    Update server connection details.

    Used for:

        - Multi-terminal installation.
        - Manual server IP entry.

    Example:

        set_server_address(
            "192.168.1.10",
            8000
        )

    """


    global BASE_URL



    BASE_URL = (

        f"http://{host}:{port}"

    )





# ==========================================================
# Get Current Server URL
# ==========================================================

def get_server_url():

    """
    Return current server URL.

    Returns:
        str
    """

    return BASE_URL





# ==========================================================
# Send API Request
# ==========================================================

def send_request(
        endpoint,
        data=None,
        method="POST"
):
    """
    Send request to GeoMaka POS Server.

    Returns:

        dict:
            Server response.

    """


    url = (

        BASE_URL

        +

        endpoint

    )



    try:


        if method.upper() == "GET":


            response = requests.get(

                url,

                params=data,

                timeout=REQUEST_TIMEOUT

            )


        else:


            response = requests.post(

                url,

                json=data,

                timeout=REQUEST_TIMEOUT

            )



        response.raise_for_status()



        return response.json()



    except requests.exceptions.ConnectionError:


        return {

            "status":
                "error",

            "message":
                "Cannot connect to GeoMaka POS Server."

        }



    except requests.exceptions.Timeout:


        return {

            "status":
                "error",

            "message":
                "Server response timeout."

        }



    except requests.exceptions.RequestException as error:


        return {

            "status":
                "error",

            "message":
                str(error)

        }





# ==========================================================
# Test Server Connection
# ==========================================================

def test_connection():

    """
    Test if GeoMaka POS Server is reachable.

    Returns:

        True:
            Server available.

        False:
            Server unavailable.

    """


    try:


        response = requests.get(

            BASE_URL,

            timeout=CONNECTION_TIMEOUT

        )


        return response.status_code == 200



    except Exception:


        return False