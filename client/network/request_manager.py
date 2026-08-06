"""
GeoMaka POS Request Manager

File:
client/network/request_manager.py

Purpose:
Manage client-server communication
through WebSocket connection.

Responsibilities:

- Validate client requests.
- Send requests through WebSocket.
- Handle communication errors.
- Return server responses.

Company:
GeoMaka Technologies
"""


from client.network.websocket_client import (
    send_request as websocket_send_request
)



# ==========================================================
# Send Request
# ==========================================================

def send_request(
        request_data,
        timeout=10
):
    """
    Send request through WebSocket.

    Args:
        request_data:
            Dictionary containing action
            and request information.

        timeout:
            Response waiting time.

    Returns:
        dict:
            Server response.
    """


    if not request_data:


        return {


            "success":

                False,


            "message":

                "Empty request."

        }



    try:


        response = websocket_send_request(

            request_data,

            timeout

        )


        return response



    except Exception as error:


        print(

            "Request manager error:",

            error

        )


        return {


            "success":

                False,


            "message":

                str(error)

        }



# ==========================================================
# Send Authentication Request
# ==========================================================

def send_auth_request(
        username,
        password
):
    """
    Send login request.
    """


    return send_request(

        {

            "action":

                "login",


            "username":

                username,


            "password":

                password

        }

    )



# ==========================================================
# Send User Management Request
# ==========================================================

def send_user_request(
        action,
        data=None
):
    """
    Send user management action.

    Actions:

    - get_users
    - create_user
    - update_user
    - reset_password
    - toggle_user_status
    - delete_user
    """


    request = {


        "action":

            action

    }



    if data:


        request.update(

            data

        )



    return send_request(

        request

    )



# ==========================================================
# Send System Request
# ==========================================================

def send_system_request(
        action,
        data=None
):
    """
    Send general system request.
    """


    request = {


        "action":

            action

    }



    if data:


        request.update(

            data

        )



    return send_request(

        request

    )