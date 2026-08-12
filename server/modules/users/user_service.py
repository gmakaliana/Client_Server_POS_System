"""
GeoMaka POS User Service

File:
server/modules/users/user_service.py

Purpose:
Provide server-side user management
business logic.

Responsibilities:

- Create users.
- Retrieve users.
- Retrieve single user.
- Update users.
- Update own profile.
- Reset passwords.
- Change own password.
- Toggle account status.
- Delete users.
- Enforce user management permissions.

Company:
GeoMaka Technologies
"""


from server.database.queries import (
    fetch_query,
    execute_query
)


from server.auth.password_utils import (
    hash_password,
    verify_password
)


from server.auth.permissions import (
    can_access_user_management,
    can_view_user,
    can_create_user,
    can_edit_user,
    can_change_role,
    can_delete_user,
    can_reset_password,
    can_edit_own_profile,
    can_change_own_password,
    permission_denied
)


# ==========================================================
# GET ALL USERS
# ==========================================================

def get_users(
    requester
):
    """
    Retrieve users visible to the requesting user.

    Args:
        requester (dict):
            Authenticated user requesting the list.

    Returns:
        list:
            Users the requester is allowed to view.
    """

    try:

        # ==================================================
        # Check User Management Access
        # ==================================================

        if not can_access_user_management(
            requester
        ):

            return []


        # ==================================================
        # Retrieve Users
        # ==================================================

        query = """

            SELECT

                user_id,

                username,

                role,

                first_name,

                last_name,

                phone,

                email,

                must_change_password,

                is_active,

                last_login,

                created_at

            FROM users

            ORDER BY username;

        """


        users = fetch_query(
            query
        )


        formatted_users = []


        # ==================================================
        # Apply Role-Based Visibility
        # ==================================================

        for user in users:

            if not can_view_user(
                requester,
                user["role"]
            ):

                continue


            formatted_users.append(
                {

                    "user_id":
                        user["user_id"],

                    "username":
                        user["username"],

                    "role":
                        user["role"],

                    "first_name":
                        user["first_name"],

                    "last_name":
                        user["last_name"],

                    "phone":
                        user["phone"],

                    "email":
                        user["email"],

                    "password_status":
                        (
                            "Temporary"

                            if user["must_change_password"]

                            else

                            "Changed"
                        ),

                    "account_status":
                        (
                            "Active"

                            if user["is_active"]

                            else

                            "Inactive"
                        ),

                    "last_login":
                        user["last_login"],

                    "created_date":
                        user["created_at"]

                }
            )


        return formatted_users


    except Exception as error:

        print(
            "Get users error:",
            error
        )

        return []


# ==========================================================
# GET SINGLE USER
# ==========================================================

def get_user_by_id(
    requester,
    user_id
):
    """
    Retrieve one user if the requester is
    allowed to view that user's role.

    Args:
        requester (dict):
            Authenticated requesting user.

        user_id:
            ID of target user.

    Returns:
        dict or None:
            User information or None.
    """

    try:

        # ==================================================
        # Check User Management Access
        # ==================================================

        if not can_access_user_management(
            requester
        ):

            return None


        # ==================================================
        # Retrieve User
        # ==================================================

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

            WHERE user_id = %s

            LIMIT 1

            """,

            (
                user_id,
            )

        )


        if not users:

            return None


        target_user = users[0]


        # ==================================================
        # Check Target Visibility
        # ==================================================

        if not can_view_user(
            requester,
            target_user["role"]
        ):

            return None


        return target_user


    except Exception as error:

        print(
            "Get user by id error:",
            error
        )

        return None


# ==========================================================
# CREATE USER
# ==========================================================

def create_user(
    requester,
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

    The requester must have permission to
    create the requested role.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_create_user(
            requester,
            role
        ):

            return permission_denied()


        # ==================================================
        # Validate Username
        # ==================================================

        if not username or not username.strip():

            return {
                "success": False,
                "message": "Username is required."
            }


        # ==================================================
        # Validate Password
        # ==================================================

        if not password:

            return {
                "success": False,
                "message": "Password is required."
            }


        username = username.strip()


        # ==================================================
        # Check Username
        # ==================================================

        existing_users = fetch_query(

            """

            SELECT

                user_id

            FROM users

            WHERE username = %s

            LIMIT 1

            """,

            (
                username,
            )

        )


        if existing_users:

            return {
                "success": False,
                "message": "Username already exists."
            }


        # ==================================================
        # Hash Password
        # ==================================================

        password_hash = hash_password(
            password
        )


        # ==================================================
        # Create User
        #
        # New users receive a temporary password.
        # ==================================================

        execute_query(

            """

            INSERT INTO users

            (

                username,

                password_hash,

                role,

                first_name,

                last_name,

                phone,

                email,

                must_change_password,

                is_active

            )

            VALUES

            (

                %s,

                %s,

                %s,

                %s,

                %s,

                %s,

                %s,

                TRUE,

                TRUE

            )

            """,

            (

                username,

                password_hash,

                role,

                first_name,

                last_name,

                phone,

                email

            )

        )


        return {
            "success": True,
            "message": "User created successfully."
        }


    except Exception as error:

        print(
            "Create user error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# UPDATE USER
# ==========================================================

def update_user(
    requester,
    user_id,
    role,
    first_name,
    last_name,
    phone,
    email,
    is_active
):
    """
    Update another user's information.

    This function is for administrative
    User Management operations.

    A user cannot use this function to
    edit their own profile.
    """

    try:

        # ==================================================
        # Retrieve Target User
        # ==================================================

        target_users = fetch_query(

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

            WHERE user_id = %s

            LIMIT 1

            """,

            (
                user_id,
            )

        )


        if not target_users:

            return {
                "success": False,
                "message": "User not found."
            }


        target_user = target_users[0]


        # ==================================================
        # Check Edit Permission
        # ==================================================

        if not can_edit_user(
            requester,
            target_user
        ):

            return permission_denied()


        # ==================================================
        # Check Role Change
        # ==================================================

        if role != target_user["role"]:

            if not can_change_role(
                requester,
                target_user,
                role
            ):

                return permission_denied()


        # ==================================================
        # Update User
        # ==================================================

        execute_query(

            """

            UPDATE users

            SET

                role = %s,

                first_name = %s,

                last_name = %s,

                phone = %s,

                email = %s,

                is_active = %s

            WHERE user_id = %s

            """,

            (

                role,

                first_name,

                last_name,

                phone,

                email,

                is_active,

                user_id

            )

        )


        return {
            "success": True,
            "message": "User updated successfully."
        }


    except Exception as error:

        print(
            "Update user error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# UPDATE OWN PROFILE
# ==========================================================

def update_own_profile(
    requester,
    username,
    first_name,
    last_name,
    phone,
    email
):
    """
    Update the authenticated user's own profile.

    Allowed roles:

        System Admin
        Default Admin
        Admin

    Editable fields:

        Username
        First Name
        Last Name
        Phone
        Email

    The user's role and account status cannot
    be changed through this function.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_edit_own_profile(
            requester
        ):

            return permission_denied()


        # ==================================================
        # Validate User ID
        # ==================================================

        user_id = requester.get(
            "user_id"
        )


        if user_id is None:

            return {
                "success": False,
                "message": "Authenticated user ID is missing."
            }


        # ==================================================
        # Validate Username
        # ==================================================

        if not username or not username.strip():

            return {
                "success": False,
                "message": "Username is required."
            }


        username = username.strip()


        # ==================================================
        # Check Username Availability
        #
        # Exclude the current user's own username.
        # ==================================================

        existing_users = fetch_query(

            """

            SELECT

                user_id

            FROM users

            WHERE

                username = %s

                AND user_id != %s

            LIMIT 1

            """,

            (

                username,

                user_id

            )

        )


        if existing_users:

            return {
                "success": False,
                "message": "Username already exists."
            }


        # ==================================================
        # Update Own Profile
        # ==================================================

        execute_query(

            """

            UPDATE users

            SET

                username = %s,

                first_name = %s,

                last_name = %s,

                phone = %s,

                email = %s

            WHERE user_id = %s

            """,

            (

                username,

                first_name,

                last_name,

                phone,

                email,

                user_id

            )

        )


        return {
            "success": True,
            "message": "Profile updated successfully."
        }


    except Exception as error:

        print(
            "Update own profile error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# RESET PASSWORD
# ==========================================================

def reset_password(
    requester,
    user_id,
    new_password
):
    """
    Reset another user's password.

    The permission system determines whether
    the requester is allowed to reset the
    target user's password.

    The System Admin password can only be
    reset by the authenticated System Admin
    themselves.
    """

    try:

        # ==================================================
        # Retrieve Target User
        # ==================================================

        target_users = fetch_query(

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

            WHERE user_id = %s

            LIMIT 1

            """,

            (
                user_id,
            )

        )


        if not target_users:

            return {
                "success": False,
                "message": "User not found."
            }


        target_user = target_users[0]


        # ==================================================
        # Check Permission
        # ==================================================

        if not can_reset_password(
            requester,
            target_user
        ):

            return permission_denied()


        # ==================================================
        # Validate Password
        # ==================================================

        if not new_password:

            return {
                "success": False,
                "message": "New password is required."
            }


        # ==================================================
        # Hash Password
        # ==================================================

        password_hash = hash_password(
            new_password
        )


        # ==================================================
        # Reset Password
        #
        # Administrative password reset requires
        # the user to change the password again.
        # ==================================================

        execute_query(

            """

            UPDATE users

            SET

                password_hash = %s,

                must_change_password = TRUE,

                last_password_change =
                    CURRENT_TIMESTAMP

            WHERE user_id = %s

            """,

            (

                password_hash,

                user_id

            )

        )


        return {
            "success": True,
            "message": "Password reset successfully."
        }


    except Exception as error:

        print(
            "Reset password error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# CHANGE OWN PASSWORD
# ==========================================================

def change_own_password(
    requester,
    current_password,
    new_password
):
    """
    Change the authenticated user's own password.

    Allowed roles:

        System Admin
        Default Admin
        Admin

    The current password must be supplied.

    The new password becomes the user's
    permanent password.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_change_own_password(
            requester
        ):

            return permission_denied()


        # ==================================================
        # Validate User ID
        # ==================================================

        user_id = requester.get(
            "user_id"
        )


        if user_id is None:

            return {
                "success": False,
                "message": "Authenticated user ID is missing."
            }


        # ==================================================
        # Validate Current Password
        # ==================================================

        if not current_password:

            return {
                "success": False,
                "message": "Current password is required."
            }


        # ==================================================
        # Validate New Password
        # ==================================================

        if not new_password:

            return {
                "success": False,
                "message": "New password is required."
            }


        # ==================================================
        # Prevent Reusing Current Password
        # ==================================================

        if current_password == new_password:

            return {
                "success": False,
                "message":
                    "New password must be different "
                    "from the current password."
            }


        # ==================================================
        # Retrieve Current Password Hash
        # ==================================================

        users = fetch_query(

            """

            SELECT

                user_id,

                password_hash

            FROM users

            WHERE user_id = %s

            LIMIT 1

            """,

            (
                user_id,
            )

        )


        if not users:

            return {
                "success": False,
                "message": "User not found."
            }


        stored_password_hash = users[0][
            "password_hash"
        ]


        # ==================================================
        # Verify Current Password
        # ==================================================

        if not verify_password(
            current_password,
            stored_password_hash
        ):

            return {
                "success": False,
                "message": "Current password is incorrect."
            }


        # ==================================================
        # Hash New Password
        # ==================================================

        new_password_hash = hash_password(
            new_password
        )


        # ==================================================
        # Update Own Password
        #
        # A successful own-password change removes
        # the temporary-password requirement.
        # ==================================================

        execute_query(

            """

            UPDATE users

            SET

                password_hash = %s,

                must_change_password = FALSE,

                last_password_change =
                    CURRENT_TIMESTAMP

            WHERE user_id = %s

            """,

            (

                new_password_hash,

                user_id

            )

        )


        return {
            "success": True,
            "message": "Password changed successfully."
        }


    except Exception as error:

        print(
            "Change own password error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# TOGGLE USER STATUS
# ==========================================================

def toggle_user_status(
    requester,
    user_id
):
    """
    Activate or deactivate a user.

    Account status is treated as an
    administrative User Management operation.

    System Admin accounts cannot be deactivated.

    Users cannot deactivate themselves.
    """

    try:

        # ==================================================
        # Retrieve Target User
        # ==================================================

        target_users = fetch_query(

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

            WHERE user_id = %s

            LIMIT 1

            """,

            (
                user_id,
            )

        )


        if not target_users:

            return {
                "success": False,
                "message": "User not found."
            }


        target_user = target_users[0]


        # ==================================================
        # Check Edit Permission
        #
        # can_edit_user() already protects:
        #
        # - System Admin account
        # - Self-editing
        # - Unauthorized roles
        # ==================================================

        if not can_edit_user(
            requester,
            target_user
        ):

            return permission_denied()


        # ==================================================
        # Toggle Status
        # ==================================================

        execute_query(

            """

            UPDATE users

            SET

                is_active = NOT is_active

            WHERE user_id = %s

            """,

            (
                user_id,
            )

        )


        return {
            "success": True,
            "message": "User status updated."
        }


    except Exception as error:

        print(
            "Toggle status error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# DELETE USER
# ==========================================================

def delete_user(
    requester,
    user_id
):
    """
    Permanently delete a user.

    The requester must have permission to
    delete the target user.

    System Admin accounts cannot be deleted.

    Users cannot delete themselves.
    """

    try:

        # ==================================================
        # Retrieve Target User
        # ==================================================

        target_users = fetch_query(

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

            WHERE user_id = %s

            LIMIT 1

            """,

            (
                user_id,
            )

        )


        if not target_users:

            return {
                "success": False,
                "message": "User not found."
            }


        target_user = target_users[0]


        # ==================================================
        # Check Permission
        # ==================================================

        if not can_delete_user(
            requester,
            target_user
        ):

            return permission_denied()


        # ==================================================
        # Delete User
        # ==================================================

        execute_query(

            """

            DELETE FROM users

            WHERE user_id = %s

            """,

            (
                user_id,
            )

        )


        return {
            "success": True,
            "message": "User deleted successfully."
        }


    except Exception as error:

        print(
            "Delete user error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }
    