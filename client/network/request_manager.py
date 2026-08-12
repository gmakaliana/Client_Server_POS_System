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
- Provide user management request helpers.
- Provide own-profile request helpers.
- Provide password management request helpers.

Security Note:
    This module does not enforce server-side permissions.

    The server remains the final security authority.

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

    Args:
        message (str):
            Error message.

    Returns:
        dict:
            Standard failed response.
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
        request_data (dict):
            Dictionary containing action
            and request information.

        timeout (int):
            Maximum waiting time in seconds.

    Returns:
        dict:
            Server response.
    """

    # ======================================================
    # Validate Request
    # ======================================================

    if not request_data:

        return error_response(
            "Empty request."
        )


    if not isinstance(
        request_data,
        dict
    ):

        return error_response(
            "Invalid request format."
        )


    # ======================================================
    # Validate Action
    # ======================================================

    if "action" not in request_data:

        return error_response(
            "Missing request action."
        )


    action = request_data.get(
        "action"
    )


    if not action:

        return error_response(
            "Missing request action."
        )


    # ======================================================
    # Check WebSocket Connection
    # ======================================================

    if not is_websocket_connected():

        return error_response(
            "Server connection unavailable."
        )


    # ======================================================
    # Send Request
    # ======================================================

    try:

        response = websocket_send_request(

            request_data,

            timeout

        )


        # ==================================================
        # Validate Server Response
        # ==================================================

        if not response:

            return error_response(
                "Empty server response."
            )


        if not isinstance(
            response,
            dict
        ):

            return error_response(
                "Invalid server response."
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

    Args:
        username (str):
            Username.

        password (str):
            Password.

    Returns:
        dict:
            Server authentication response.

    Expected response:

        {
            "success": True/False,
            "user": {...}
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

    Returns:
        dict:
            Server response.
    """

    return send_request(

        {

            "action":
                "logout"

        }

    )


# ==========================================================
# Change Own Password
# ==========================================================

def change_my_password_request(
    current_password,
    new_password
):
    """
    Change the authenticated user's own password.

    This operation is for the currently logged-in
    user only.

    The server identifies the authenticated user
    from the authenticated request context.

    Supported roles according to client RBAC:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.

    Args:
        current_password (str):
            Current password.

        new_password (str):
            New password.

    Returns:
        dict:
            Server response.
    """

    if not current_password:

        return error_response(
            "Current password is required."
        )


    if not new_password:

        return error_response(
            "New password is required."
        )


    return send_request(

        {

            "action":
                "change_my_password",

            "current_password":
                current_password,

            "new_password":
                new_password

        }

    )


# ==========================================================
# Change Password Compatibility Request
# ==========================================================

def send_change_password_request(
    user_id,
    current_password,
    new_password
):
    """
    Compatibility wrapper for the previous
    change-password request.

    The current server API handles own-password
    changes through:

        change_my_password

    Therefore user_id is retained only for
    backward compatibility.

    The server identifies the authenticated user
    from the authenticated request context.

    Args:
        user_id:
            Retained for backward compatibility.

        current_password (str):
            Current password.

        new_password (str):
            New password.

    Returns:
        dict:
            Server response.
    """

    return change_my_password_request(

        current_password,

        new_password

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

        get_users
        get_user
        create_user
        update_user
        update_my_profile
        reset_password
        change_my_password
        toggle_user_status
        delete_user

    Args:
        action (str):
            User action.

        data (dict):
            Optional request data.

    Returns:
        dict:
            Server response.
    """

    if not action:

        return error_response(
            "User action is required."
        )


    request = {

        "action":
            action

    }


    if data is not None:

        if not isinstance(
            data,
            dict
        ):

            return error_response(
                "Invalid user request data."
            )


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
    Retrieve users visible to the
    authenticated user.

    Returns:
        dict:
            Server response containing users.
    """

    return send_user_request(

        "get_users"

    )


# ==========================================================
# Get Single User
# ==========================================================

def get_user_request(
    user_id
):
    """
    Retrieve a single user.

    Args:
        user_id:
            ID of the requested user.

    Returns:
        dict:
            Server response.
    """

    if user_id is None:

        return error_response(
            "User ID is required."
        )


    return send_user_request(

        "get_user",

        {

            "user_id":
                user_id

        }

    )


# ==========================================================
# Create User
# ==========================================================

def create_user_request(
    user_data
):
    """
    Create a new user.

    Expected user_data:

        {
            "username": "...",
            "password": "...",
            "role": "...",
            "first_name": "...",
            "last_name": "...",
            "phone": "...",
            "email": "..."
        }

    Returns:
        dict:
            Server response.
    """

    if not user_data:

        return error_response(
            "User data is required."
        )


    if not isinstance(
        user_data,
        dict
    ):

        return error_response(
            "Invalid user data."
        )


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
    Update another user's account.

    This is an administrative operation.

    Expected user_data:

        {
            "user_id": ...,
            "role": "...",
            "first_name": "...",
            "last_name": "...",
            "phone": "...",
            "email": "...",
            "is_active": True/False
        }

    Returns:
        dict:
            Server response.
    """

    if not user_data:

        return error_response(
            "User data is required."
        )


    if not isinstance(
        user_data,
        dict
    ):

        return error_response(
            "Invalid user data."
        )


    if "user_id" not in user_data:

        return error_response(
            "User ID is required."
        )


    return send_user_request(

        "update_user",

        user_data

    )


# ==========================================================
# Update My Profile
# ==========================================================

def update_my_profile_request(
    profile_data
):
    """
    Update the authenticated user's own profile.

    Supported fields:

        username
        first_name
        last_name
        phone
        email

    The following fields are intentionally
    NOT supported:

        user_id
        role
        password
        is_active
        account_status

    Supported roles according to client RBAC:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.

    The server remains the final
    authorization authority.

    Args:
        profile_data (dict):
            Own profile information.

    Returns:
        dict:
            Server response.
    """

    if not profile_data:

        return error_response(
            "Profile data is required."
        )


    if not isinstance(
        profile_data,
        dict
    ):

        return error_response(
            "Invalid profile data."
        )


    # ======================================================
    # Only Allow Own Profile Fields
    # ======================================================

    allowed_fields = {

        "username",

        "first_name",

        "last_name",

        "phone",

        "email"

    }


    cleaned_data = {}


    for field in allowed_fields:

        if field in profile_data:

            cleaned_data[field] = profile_data[field]


    if not cleaned_data:

        return error_response(
            "No valid profile fields were provided."
        )


    return send_user_request(

        "update_my_profile",

        cleaned_data

    )


# ==========================================================
# Reset Another User's Password
# ==========================================================

def reset_password_request(
    user_id,
    new_password
):
    """
    Reset another user's password.

    This is an administrative password
    reset operation.

    Args:
        user_id:
            Target user ID.

        new_password (str):
            New password.

    Returns:
        dict:
            Server response.
    """

    if user_id is None:

        return error_response(
            "User ID is required."
        )


    if not new_password:

        return error_response(
            "New password is required."
        )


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
    Delete a user account.

    Args:
        user_id:
            Target user ID.

    Returns:
        dict:
            Server response.
    """

    if user_id is None:

        return error_response(
            "User ID is required."
        )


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
    Activate or deactivate a user account.

    Args:
        user_id:
            Target user ID.

    Returns:
        dict:
            Server response.
    """

    if user_id is None:

        return error_response(
            "User ID is required."
        )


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
    Request a server-side permission check.

    This helper is retained for compatibility.

    Important:

        The client should normally use
        client/auth/permissions.py for GUI
        visibility.

        The server remains responsible for
        final authorization.

    Args:
        action (str):
            Permission-related server action.

    Returns:
        dict:
            Server response.
    """

    if not action:

        return error_response(
            "Permission action is required."
        )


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
    Send a general system request.

    Args:
        action (str):
            System action.

        data (dict):
            Optional request data.

    Returns:
        dict:
            Server response.
    """

    if not action:

        return error_response(
            "System action is required."
        )


    request = {

        "action":
            action

    }


    if data is not None:

        if not isinstance(
            data,
            dict
        ):

            return error_response(
                "Invalid system request data."
            )


        request.update(
            data
        )


    return send_request(
        request
    )