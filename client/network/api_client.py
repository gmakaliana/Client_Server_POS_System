"""
GeoMaka POS API Client

File:
    client/network/api_client.py

Purpose:
    Provide communication between
    GeoMaka POS Client and Server.

Responsibilities:
    - Send requests to server.
    - Receive server responses.
    - Handle connection failures.
    - Manage server URL.

Company:
    GeoMaka Technologies
"""


import requests



# ==========================================================
# Server Configuration
# ==========================================================

SERVER_HOST = "127.0.0.1"

SERVER_PORT = 8000


BASE_URL = (
    f"http://{SERVER_HOST}:{SERVER_PORT}"
)





# ==========================================================
# Update Server Address
# ==========================================================

def set_server_address(
        host,
        port=8000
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
# Send API Request
# ==========================================================

def send_request(
        endpoint,
        data=None,
        method="POST"
):
    """
    Send request to GeoMaka POS Server.

    Args:

        endpoint (str):
            API endpoint.

        data (dict):
            Request data.

        method (str):
            HTTP method.

    Returns:

        dict:
            Server response.

        None:
            Connection failure.

    """


    url = (
        BASE_URL
        +
        endpoint
    )


    try:


        if method == "GET":


            response = requests.get(

                url,

                params=data,

                timeout=10

            )



        else:


            response = requests.post(

                url,

                json=data,

                timeout=10

            )



        response.raise_for_status()



        return response.json()



    except requests.exceptions.ConnectionError:


        return {

            "status":
                "error",

            "message":
                "Cannot connect to server."

        }



    except requests.exceptions.Timeout:


        return {

            "status":
                "error",

            "message":
                "Server timeout."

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
    Test connection with GeoMaka POS Server.

    Returns:
        True:
            Server reachable.

        False:
            Server unavailable.
    """


    try:


        response = requests.get(

            BASE_URL,

            timeout=5

        )


        return response.status_code == 200



    except:


        return False