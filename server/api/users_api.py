"""
GeoMaka POS Users API Handler

File:
server/api/users_api.py

Purpose:
Handle user management WebSocket actions.

Responsibilities:

- Receive user actions.
- Validate requests.
- Apply RBAC permissions.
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


from server.auth.permissions import (

    can_create_user,

    can_edit_user,

    can_change_role,

    can_reset_password,

    can_delete_user

)



# ==========================================================
# Handle User Requests
# ==========================================================

def handle_users_request(request):
    """
    Process user management actions.

    Args:
        request(dict):
            WebSocket request.

    Returns:
        dict:
            Response.
    """


    try:

        action = request.get(
            "action"
        )


        current_user = request.get(
            "current_user"
        )



        # ==================================================
        # GET USERS
        # ==================================================

        if action == "get_users":


            return {

                "success": True,

                "users": get_users()

            }



        # ==================================================
        # CREATE USER
        # ==================================================

        if action == "create_user":


            new_role = request.get(
                "role"
            )


            if not can_create_user(
                current_user,
                new_role
            ):


                return {

                    "success": False,

                    "message":
                        "Permission denied."

                }



            required_fields = [

                "username",

                "password",

                "role",

                "first_name",

                "last_name"

            ]



            if not validate_fields(
                request,
                required_fields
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

                role=new_role,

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

        if action == "update_user":


            target_user = request.get(
                "target_user"
            )


            if not can_edit_user(

                current_user,

                target_user

            ):


                return {

                    "success": False,

                    "message":
                        "Permission denied."

                }



            if request.get("role") != target_user.get("role"):


                if not can_change_role(

                    current_user,

                    target_user,

                    request.get("role")

                ):


                    return {

                        "success": False,

                        "message":
                            "Cannot change this role."

                    }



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

        if action == "reset_password":


            target_user = request.get(
                "target_user"
            )


            if not can_reset_password(

                current_user,

                target_user

            ):


                return {

                    "success": False,

                    "message":
                        "Permission denied."

                }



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

        if action == "toggle_user_status":


            target_user = request.get(
                "target_user"
            )


            if not can_edit_user(

                current_user,

                target_user

            ):


                return {

                    "success": False,

                    "message":
                        "Permission denied."

                }



            return toggle_user_status(

                user_id=request.get(
                    "user_id"
                )

            )



        # ==================================================
        # DELETE USER
        # ==================================================

        if action == "delete_user":


            target_user = request.get(
                "target_user"
            )


            if not can_delete_user(

                current_user,

                target_user

            ):


                return {

                    "success": False,

                    "message":
                        "Permission denied."

                }



            return delete_user(

                user_id=request.get(
                    "user_id"
                )

            )



        return {

            "success": False,

            "message":
                "Unknown user action."

        }



    except Exception as error:


        print(

            "Users API error:",

            error

        )


        return {

            "success": False,

            "message":
                str(error)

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