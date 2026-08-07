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
- Format server responses.
- Provide reusable request helpers.

Company:
GeoMaka Technologies
"""


from client.network.websocket_client import (
    send_request as websocket_send_request,
    is_websocket_connected
)



# ==========================================================
# Create Error Response
# ==========================================================

def error_response(
    message
):
    """
    Create standard failed response.
    """

    return {

        "success": False,

        "message": message

    }



# ==========================================================
# Send Request
# ==========================================================

def send_request(
    request_data,
    timeout=10
):
    """
    Send request to GeoMaka POS Server.

    Args:

        request_data:
            Dictionary containing action
            and request information.

        timeout:
            Maximum waiting time.

    Returns:

        dict:
            Server response.
    """


    if not request_data:


        return error_response(
            "Empty request."
        )



    if "action" not in request_data:


        return error_response(
            "Missing request action."
        )



    if not is_websocket_connected():


        return error_response(
            "Server connection unavailable."
        )



    try:


        response = websocket_send_request(

            request_data,

            timeout

        )



        if not response:


            return error_response(
                "Empty server response."
            )



        return response



    except Exception as error:


        print(

            "Request manager error:",

            error

        )


        return error_response(
            str(error)
        )



# ==========================================================
# Authentication Request
# ==========================================================

def send_auth_request(
    username,
    password
):
    """
    Send login request.

    Returns:

        {
            success,
            user
        }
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
# Logout Request
# ==========================================================

def send_logout_request():
    """
    Logout current user.
    """


    return send_request(

        {

            "action":
                "logout"

        }

    )



# ==========================================================
# Change Password Request
# ==========================================================

def send_change_password_request(
    user_id,
    current_password,
    new_password
):
    """
    Change current user's password.
    """


    return send_request(

        {

            "action":
                "change_password",


            "user_id":
                user_id,


            "current_password":
                current_password,


            "new_password":
                new_password

        }

    )



# ==========================================================
# User Management Request
# ==========================================================

def send_user_request(
    action,
    data=None
):
    """
    Send user management request.

    Supported actions:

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
# Get Users
# ==========================================================

def get_users_request():
    """
    Retrieve users list.
    """


    return send_user_request(

        "get_users"

    )



# ==========================================================
# Create User
# ==========================================================

def create_user_request(
    user_data
):
    """
    Create new user.
    """


    return send_user_request(

        "create_user",

        user_data

    )



# ==========================================================
# Update User
# ==========================================================

def update_user_request(
    user_data
):
    """
    Update existing user.
    """


    return send_user_request(

        "update_user",

        user_data

    )



# ==========================================================
# Reset Password
# ==========================================================

def reset_password_request(
    user_id,
    new_password
):
    """
    Reset user password.
    """


    return send_user_request(

        "reset_password",

        {

            "user_id":
                user_id,


            "new_password":
                new_password

        }

    )



# ==========================================================
# Delete User
# ==========================================================

def delete_user_request(
    user_id
):
    """
    Delete user account.
    """


    return send_user_request(

        "delete_user",

        {

            "user_id":
                user_id

        }

    )



# ==========================================================
# Toggle User Status
# ==========================================================

def toggle_user_status_request(
    user_id
):
    """
    Activate/deactivate user.
    """


    return send_user_request(

        "toggle_user_status",

        {

            "user_id":
                user_id

        }

    )



# ==========================================================
# Permission Related Requests
# ==========================================================

def request_user_permission_check(
    action
):
    """
    Placeholder for future server permission checks.

    Current security model:
        Server validates permissions.

    Client uses this only
    for GUI visibility.
    """


    return send_request(

        {

            "action":
                action

        }

    )



# ==========================================================
# System Request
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