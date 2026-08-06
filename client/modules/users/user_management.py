"""
GeoMaka POS User Management Module

File:
client/modules/users/user_management.py

Purpose:
Provide client-side user management
business logic.

Responsibilities:

- Get users from server.
- Create users.
- Update users.
- Reset passwords.
- Toggle account status.
- Delete users.

Communication:
Client -> Request Manager -> WebSocket -> Server

Company:
GeoMaka Technologies
"""


from client.network.request_manager import (
    send_request
)



# ==========================================================
# Get Users
# ==========================================================

def get_users():
    """
    Retrieve all users from server.

    Returns:
        list:
            List of user records.
    """

    try:

        response = send_request(

            {
                "action":
                    "get_users"
            }

        )


        if response.get("success"):

            return response.get(
                "users",
                []
            )


        return []


    except Exception as error:

        print(
            "Get users error:",
            error
        )

        return []



# ==========================================================
# Create User
# ==========================================================

def create_user(
    username,
    password,
    role,
    first_name,
    last_name,
    phone,
    email
):
    """
    Create a new user.

    Server handles:

    - Password hashing.
    - Default security values.
    """


    if not username or not password:

        return {

            "success":
                False,

            "message":
                "Username and password are required."

        }


    try:


        request = {

            "action":
                "create_user",

            "username":
                username,

            "password":
                password,

            "role":
                role,

            "first_name":
                first_name,

            "last_name":
                last_name,

            "phone":
                phone,

            "email":
                email

        }


        return send_request(

            request

        )


    except Exception as error:


        print(
            "Create user error:",
            error
        )


        return {

            "success":
                False,

            "message":
                str(error)

        }



# ==========================================================
# Update User
# ==========================================================

def update_user(
    user_id,
    role,
    first_name,
    last_name,
    phone,
    email,
    is_active
):
    """
    Update user information.

    Restricted fields:

    - password
    - password_hash
    - created_at
    """


    try:


        request = {

            "action":
                "update_user",

            "user_id":
                user_id,

            "role":
                role,

            "first_name":
                first_name,

            "last_name":
                last_name,

            "phone":
                phone,

            "email":
                email,

            "is_active":
                is_active

        }


        return send_request(

            request

        )


    except Exception as error:


        print(
            "Update user error:",
            error
        )


        return {

            "success":
                False,

            "message":
                str(error)

        }



# ==========================================================
# Reset Password
# ==========================================================

def reset_password(
    user_id,
    new_password
):
    """
    Reset user password.

    Server will:

    - Hash password.
    - Set must_change_password=True.
    - Update password timestamp.
    """


    if not new_password:


        return {

            "success":
                False,

            "message":
                "Password cannot be empty."

        }


    try:


        request = {

            "action":
                "reset_password",

            "user_id":
                user_id,

            "new_password":
                new_password

        }


        return send_request(

            request

        )


    except Exception as error:


        print(
            "Reset password error:",
            error
        )


        return {

            "success":
                False,

            "message":
                str(error)

        }



# ==========================================================
# Toggle User Status
# ==========================================================

def toggle_user_status(
    user_id
):
    """
    Activate or deactivate user account.
    """


    try:


        request = {

            "action":
                "toggle_user_status",

            "user_id":
                user_id

        }


        return send_request(

            request

        )


    except Exception as error:


        print(
            "Toggle status error:",
            error
        )


        return {

            "success":
                False,

            "message":
                str(error)

        }



# ==========================================================
# Delete User
# ==========================================================

def delete_user(
    user_id
):
    """
    Delete user account.
    """


    try:


        request = {

            "action":
                "delete_user",

            "user_id":
                user_id

        }


        return send_request(

            request

        )


    except Exception as error:


        print(
            "Delete user error:",
            error
        )


        return {

            "success":
                False,

            "message":
                str(error)

        }