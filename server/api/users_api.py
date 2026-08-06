"""
GeoMaka POS Users API

File:
    server/api/users_api.py

Purpose:
    Handle user-related requests
    from GeoMaka POS clients.

Responsibilities:
    - Process login requests.
    - Retrieve user information.
    - Validate user permissions.
    - Connect API layer with user services.
    - Expose FastAPI user endpoints.

Company:
    GeoMaka Technologies
"""





from fastapi import APIRouter





from server.auth.authentication import (

    authenticate_user

)





from server.database.db import (

    fetch_query

)





from server.auth.permissions import (

    can_view_user,

    can_create_user,

    can_delete_user

)





from shared.protocol import (

    success_response,

    failed_response,

    error_response

)





# ==========================================================
# Create API Router
# ==========================================================

router = APIRouter(

    prefix="/users",

    tags=["Users"]

)









# ==========================================================
# User Login API Logic
# ==========================================================

def login_api(data):

    """
    Authenticate user.

    Args:
        data(dict):
            username
            password

    Returns:
        dict
    """



    try:


        username = data.get(

            "username"

        )


        password = data.get(

            "password"

        )





        user = authenticate_user(

            username,

            password

        )





        if user == "inactive":


            return failed_response(

                "Account is inactive."

            )





        if not user:


            return failed_response(

                "Invalid username or password."

            )





        return success_response(

            user,

            "Login successful."

        )





    except Exception as error:


        return error_response(

            str(error)

        )









# ==========================================================
# FastAPI Login Endpoint
# ==========================================================

@router.post("/login")
async def login_endpoint(data: dict):

    """
    Handle client login request.

    Request:

        {
            "username": "admin",
            "password": "password"
        }

    Returns:

        User authentication response.

    """


    return login_api(

        data

    )









# ==========================================================
# Get All Users API
# ==========================================================

def get_users_api(
        current_user
):

    """
    Return users visible to current user.

    Args:
        current_user(dict)

    Returns:
        dict
    """



    try:


        users = fetch_query(


            """

            SELECT

                user_id,

                username,

                role,

                first_name,

                last_name,

                phone,

                email,

                is_active,

                created_at


            FROM users


            ORDER BY user_id


            """


        )





        allowed_users = []





        for user in users:


            if can_view_user(


                current_user,


                user["role"]


            ):


                allowed_users.append(

                    user

                )





        return success_response(


            allowed_users,


            "Users loaded."


        )





    except Exception as error:


        return error_response(


            str(error)


        )









# ==========================================================
# Get User By ID API
# ==========================================================

def get_user_api(
        user_id
):

    """
    Return single user.

    Args:
        user_id(int)

    Returns:
        dict
    """



    try:


        users = fetch_query(


            """

            SELECT

                user_id,

                username,

                role,

                first_name,

                last_name,

                phone,

                email,

                is_active


            FROM users


            WHERE user_id=%s


            """,


            (

                user_id,

            )


        )





        if not users:


            return failed_response(

                "User not found."

            )





        return success_response(

            users[0]

        )





    except Exception as error:


        return error_response(

            str(error)

        )









# ==========================================================
# Create User API
# ==========================================================

def create_user_api(
        current_user,
        new_role
):

    """
    Check permission before creating user.

    Actual creation handled by:

        server/modules/users/user_service.py

    """



    if not can_create_user(


        current_user,


        new_role


    ):


        return failed_response(

            "Permission denied."

        )





    return success_response(

        {},

        "Permission granted."

    )









# ==========================================================
# Delete User API
# ==========================================================

def delete_user_api(
        current_user,
        target_user
):

    """
    Check permission before deleting user.
    """



    if not can_delete_user(


        current_user,


        target_user


    ):


        return failed_response(

            "Permission denied."

        )





    return success_response(

        {},

        "Permission granted."

    )