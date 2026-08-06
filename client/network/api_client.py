"""
GeoMaka POS WebSocket API Client

File:
client/network/api_client.py

Purpose:
Provide WebSocket communication between
GeoMaka POS Client and Server.

Responsibilities:

- Send actions to server.
- Receive server responses.
- Handle connection errors.
- Provide reusable communication function.

Company:
GeoMaka Technologies
"""


from client.network.websocket_client import (
    send_request as websocket_send_request
)



# ==========================================================
# Send Request
# ==========================================================

def send_request(request_data):
    """
    Send request to GeoMaka POS Server
    through WebSocket.

    Args:
        request_data (dict):
            Action request.

    Returns:
        dict:
            Server response.
    """


    try:


        if not request_data:


            return {

                "success": False,

                "message":
                    "Empty request."

            }



        response = websocket_send_request(
            request_data
        )


        if response is None:


            return {

                "success": False,

                "message":
                    "No response from server."

            }



        return response



    except Exception as error:


        print(
            "API Client Error:",
            error
        )


        return {


            "success": False,

            "message":
                str(error)

        }



# ==========================================================
# Test Connection
# ==========================================================

def test_connection():
    """
    Test WebSocket connection.

    Returns:
        bool
    """


    try:


        from client.network.websocket_client import (
            websocket_connection
        )


        return websocket_connection is not None



    except Exception:


        return False