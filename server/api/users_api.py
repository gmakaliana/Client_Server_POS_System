"""
GeoMaka POS Users API Handler

File:
server/api/users_api.py

Purpose:
Handle user management WebSocket actions.

Responsibilities:

- Receive user actions.
- Validate requests.
- Identify authenticated requester.
- Route requests to user service.
- Return responses.
- Handle authenticated user's own profile updates.
- Handle authenticated user's own password changes.
- Handle administrative password resets.
- Handle user status changes.
- Handle user deletion.

Company:
GeoMaka Technologies
"""


from server.modules.users.user_service import (
    get_users,
    get_user_by_id,
    create_user,
    update_user,
    update_own_profile,
    reset_password,
    change_own_password,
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
        request (dict):
            WebSocket request.

    Returns:
        dict:
            Response.
    """

    try:

        # ==================================================
        # Validate Request
        # ==================================================

        if not request:

            return {
                "success": False,
                "message": "Invalid request."
            }


        # ==================================================
        # Get Action
        # ==================================================

        action = request.get(
            "action"
        )


        if not action:

            return {
                "success": False,
                "message": "User action is required."
            }


        # ==================================================
        # Get Authenticated Requester
        #
        # The authenticated user must be attached to
        # the request by the WebSocket/authentication layer.
        #
        # The API does not trust a client-supplied user
        # identity as proof of authorization.
        #
        # The service layer performs the final permission
        # checks.
        # ==================================================

        current_user = request.get(
            "current_user"
        )


        if not current_user:

            return {
                "success": False,
                "message": "Authentication required."
            }


        # ==================================================
        # GET USERS
        # ==================================================

        if action == "get_users":

            users = get_users(
                current_user
            )


            return {
                "success": True,
                "users": users
            }


        # ==================================================
        # GET SINGLE USER
        # ==================================================

        if action == "get_user":

            user_id = request.get(
                "user_id"
            )


            if user_id is None:

                return {
                    "success": False,
                    "message": "User ID is required."
                }


            user = get_user_by_id(

                requester=current_user,

                user_id=user_id

            )


            if not user:

                return {
                    "success": False,
                    "message":
                        "User not found or permission denied."
                }


            return {
                "success": True,
                "user": user
            }


        # ==================================================
        # CREATE USER
        #
        # Permission rules are enforced by:
        #
        # server/auth/permissions.py
        #
        # System Admin:
        #     Can create Default Admin, Admin, Cashier.
        #
        # Default Admin:
        #     Can create Admin, Cashier.
        #
        # Admin:
        #     Can create Cashier.
        #
        # Cashier:
        #     Cannot create users.
        # ==================================================

        if action == "create_user":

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

                requester=current_user,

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
        #
        # Administrative user-management operation.
        #
        # This operation is for editing another user's:
        #
        # - Role
        # - First Name
        # - Last Name
        # - Phone
        # - Email
        # - Account Status
        #
        # Own-profile editing must use:
        #
        # update_my_profile
        #
        # Permission checks are performed by
        # server/modules/users/user_service.py.
        # ==================================================

        if action == "update_user":

            user_id = request.get(
                "user_id"
            )


            if user_id is None:

                return {
                    "success": False,
                    "message": "User ID is required."
                }


            required_fields = [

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


            # --------------------------------------------------
            # Validate Account Status
            #
            # is_active must be explicitly supplied.
            # This prevents accidentally changing a user's
            # account status to NULL.
            # --------------------------------------------------

            if "is_active" not in request:

                return {
                    "success": False,
                    "message":
                        "Account status is required."
                }


            is_active = request.get(
                "is_active"
            )


            if not isinstance(
                is_active,
                bool
            ):

                return {
                    "success": False,
                    "message":
                        "Account status must be true or false."
                }


            return update_user(

                requester=current_user,

                user_id=user_id,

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

                is_active=is_active

            )


        # ==================================================
        # UPDATE OWN PROFILE
        #
        # Allowed fields:
        #
        # - Username
        # - First Name
        # - Last Name
        # - Phone
        # - Email
        #
        # The user's:
        #
        # - Role
        # - Account status
        #
        # cannot be changed through this operation.
        #
        # Permission rules:
        #
        # System Admin:
        #     Allowed
        #
        # Default Admin:
        #     Allowed
        #
        # Admin:
        #     Allowed
        #
        # Cashier:
        #     Not allowed.
        # ==================================================

        if action == "update_my_profile":

            required_fields = [

                "username",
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


            return update_own_profile(

                requester=current_user,

                username=request.get(
                    "username"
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
        # RESET PASSWORD
        #
        # Administrative password reset.
        #
        # The permission system determines which accounts
        # the requester is allowed to reset.
        #
        # System Admin:
        #     Can reset Default Admin, Admin and Cashier.
        #
        # Default Admin:
        #     Can reset Default Admin, Admin and Cashier.
        #
        # Admin:
        #     Can reset Admin and Cashier.
        #
        # System Admin's password:
        #     Only the authenticated System Admin can reset
        #     their own password through the server permission
        #     function.
        # ==================================================

        if action == "reset_password":

            user_id = request.get(
                "user_id"
            )


            if user_id is None:

                return {
                    "success": False,
                    "message": "User ID is required."
                }


            new_password = request.get(
                "new_password"
            )


            if not new_password:

                return {
                    "success": False,
                    "message":
                        "New password is required."
                }


            return reset_password(

                requester=current_user,

                user_id=user_id,

                new_password=new_password

            )


        # ==================================================
        # CHANGE OWN PASSWORD
        #
        # Changes the authenticated user's own password.
        #
        # The user must provide:
        #
        # - Current password
        # - New password
        #
        # Allowed:
        #
        # System Admin
        # Default Admin
        # Admin
        #
        # Cashier:
        #     Not allowed through this permission system.
        # ==================================================

        if action == "change_my_password":

            current_password = request.get(
                "current_password"
            )


            new_password = request.get(
                "new_password"
            )


            if not current_password:

                return {
                    "success": False,
                    "message":
                        "Current password is required."
                }


            if not new_password:

                return {
                    "success": False,
                    "message":
                        "New password is required."
                }


            return change_own_password(

                requester=current_user,

                current_password=current_password,

                new_password=new_password

            )


        # ==================================================
        # TOGGLE USER STATUS
        #
        # Activates/deactivates another user's account.
        #
        # This is treated as an administrative edit
        # operation by the user service.
        #
        # System Admin:
        #     Can manage Default Admin, Admin, Cashier.
        #
        # Default Admin:
        #     Can manage Admin, Cashier.
        #
        # Admin:
        #     Can manage Cashier.
        #
        # System Admin account:
        #     Cannot be deactivated.
        #
        # Own account:
        #     Cannot be changed through this operation.
        # ==================================================

        if action == "toggle_user_status":

            user_id = request.get(
                "user_id"
            )


            if user_id is None:

                return {
                    "success": False,
                    "message": "User ID is required."
                }


            return toggle_user_status(

                requester=current_user,

                user_id=user_id

            )


        # ==================================================
        # DELETE USER
        #
        # Permanently deletes another user.
        #
        # System Admin:
        #     Can delete Default Admin, Admin, Cashier.
        #
        # Default Admin:
        #     Can delete Admin, Cashier.
        #
        # Admin:
        #     Can delete Cashier.
        #
        # Cashier:
        #     Cannot delete users.
        #
        # System Admin account:
        #     Cannot be deleted.
        #
        # Own account:
        #     Cannot be deleted.
        # ==================================================

        if action == "delete_user":

            user_id = request.get(
                "user_id"
            )


            if user_id is None:

                return {
                    "success": False,
                    "message": "User ID is required."
                }


            return delete_user(

                requester=current_user,

                user_id=user_id

            )


        # ==================================================
        # UNKNOWN ACTION
        # ==================================================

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

    Args:
        data (dict):
            Request data.

        fields (list):
            Required field names.

    Returns:
        bool:
            True if all required fields exist
            and contain valid values.
    """

    if not data:

        return False


    for field in fields:

        # ==================================================
        # Check Field Exists
        # ==================================================

        if field not in data:

            return False


        value = data.get(
            field
        )


        # ==================================================
        # Check NULL
        # ==================================================

        if value is None:

            return False


        # ==================================================
        # Check Empty Strings
        # ==================================================

        if isinstance(
            value,
            str
        ):

            if not value.strip():

                return False


    return True
