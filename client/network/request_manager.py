"""
GeoMaka POS Request Manager

File:
    client/network/request_manager.py

Purpose:
    Manage client-server communication
    through WebSocket connection.

Company:
    GeoMaka Technologies
"""


from client.network.websocket_client import (
    send_request
)





# ==========================================================
# Request Manager Class
# ==========================================================

class RequestManager:

    """
    Handles requests sent to
    GeoMaka POS Server.
    """



    # ======================================================
    # Send Request
    # ======================================================

    def send_request(
            self,
            request_data
    ):

        """
        Send request through WebSocket.

        Returns:
            dict
        """


        if not request_data:


            return {


                "status":
                    "error",


                "message":
                    "Empty request."

            }



        return send_request(
            request_data
        )