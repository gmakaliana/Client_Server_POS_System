"""
GeoMaka POS Users API Handler

File:
server/api/users_api.py

Purpose:
Handle user management WebSocket actions.

Responsibilities:

- Receive user actions.
- Validate requests.
- Route to user service.
- Return responses.

Company:
GeoMaka Technologies
"""


from server.modules.users.user_service import (

    get_users,

    create_user,

    update_user,

    reset_password,

    toggle_user_status,

    delete_user

)



# ==========================================================
# Handle User Requests
# ==========================================================

def handle_users_request(request):
    """
    Process user management actions.

    Args:
        request(dict):
            WebSocket message.

    Returns:
        dict:
            Response message.
    """


    try:


        action = request.get(
            "action"
        )



        # ==================================================
        # GET USERS
        # ==================================================

        if action == "get_users":


            return {

                "success": True,

                "users":
                    get_users()

            }



        # ==================================================
        # CREATE USER
        # ==================================================

        elif action == "create_user":


            required = [

                "username",

                "password",

                "role",

                "first_name",

                "last_name"

            ]


            if not validate_fields(
                request,
                required
            ):


                return {

                    "success": False,

                    "message":
                        "Missing required fields."

                }




            return create_user(

                username=request.get(
                    "username"
                ),

                password=request.get(
                    "password"
                ),

                role=request.get(
                    "role"
                ),

                first_name=request.get(
                    "first_name"
                ),

                last_name=request.get(
                    "last_name"
                ),

                phone=request.get(
                    "phone"
                ),

                email=request.get(
                    "email"
                )

            )



        # ==================================================
        # UPDATE USER
        # ==================================================

        elif action == "update_user":


            return update_user(

                user_id=request.get(
                    "user_id"
                ),

                role=request.get(
                    "role"
                ),

                first_name=request.get(
                    "first_name"
                ),

                last_name=request.get(
                    "last_name"
                ),

                phone=request.get(
                    "phone"
                ),

                email=request.get(
                    "email"
                ),

                is_active=request.get(
                    "is_active"
                )

            )



        # ==================================================
        # RESET PASSWORD
        # ==================================================

        elif action == "reset_password":


            return reset_password(

                user_id=request.get(
                    "user_id"
                ),

                new_password=request.get(
                    "new_password"
                )

            )



        # ==================================================
        # TOGGLE STATUS
        # ==================================================

        elif action == "toggle_user_status":


            return toggle_user_status(

                user_id=request.get(
                    "user_id"
                )

            )



        # ==================================================
        # DELETE USER
        # ==================================================

        elif action == "delete_user":


            return delete_user(

                user_id=request.get(
                    "user_id"
                )

            )



        else:


            return {

                "success": False,

                "message":
                    "Unknown user action."

            }



    except Exception as error:


        print(
            "Users handler error:",
            error
        )


        return {

            "success": False,

            "message":
                "Server error processing request."

        }




# ==========================================================
# Validate Required Fields
# ==========================================================

def validate_fields(
        data,
        fields
):
    """
    Check required request fields.
    """


    for field in fields:


        if not data.get(field):

            return False


    return True