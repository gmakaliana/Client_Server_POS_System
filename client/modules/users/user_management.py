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
- Communicate through request manager.

Communication:
Client -> Request Manager -> WebSocket -> Server

Company:
GeoMaka Technologies
"""


from client.network.request_manager import (

    get_users_request,

    create_user_request,

    update_user_request,

    reset_password_request,

    toggle_user_status_request,

    delete_user_request

)



# ==========================================================
# Get Users
# ==========================================================

def get_users():
    """
    Retrieve all users from server.

    Returns:
        list:
            User records.
    """


    try:


        response = get_users_request()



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
    phone=None,
    email=None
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


        user_data = {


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



        return create_user_request(

            user_data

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

    Restricted:

    - password
    - password_hash
    - created_at
    """


    try:


        user_data = {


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



        return update_user_request(

            user_data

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
    - Update timestamp.
    """


    if not new_password:


        return {

            "success":
                False,

            "message":
                "Password cannot be empty."

        }



    try:


        return reset_password_request(

            user_id,

            new_password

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


        return toggle_user_status_request(

            user_id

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


        return delete_user_request(

            user_id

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