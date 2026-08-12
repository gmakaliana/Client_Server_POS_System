"""
GeoMaka POS User Management Module

File:
client/modules/users/user_management.py

Purpose:
Provide client-side user management
business logic.

Responsibilities:

- Get users from server.
- Get a single user from server.
- Create users.
- Update users.
- Update own profile.
- Reset passwords.
- Change own password.
- Toggle account status.
- Delete users.
- Validate client-side permissions.
- Communicate through request manager.

Communication:
Client -> Request Manager -> WebSocket -> Server

Security Note:
Client-side permissions control GUI behavior only.
The GeoMaka POS Server remains the final
security authority.

Company:
GeoMaka Technologies
"""


# ==========================================================
# Request Manager
# ==========================================================

from client.network.request_manager import (
    get_users_request,
    get_user_request,
    create_user_request,
    update_user_request,
    update_my_profile_request,
    reset_password_request,
    change_my_password_request,
    toggle_user_status_request,
    delete_user_request
)


# ==========================================================
# Session
# ==========================================================

from client.auth.session import (
    get_session_user
)


# ==========================================================
# Client Permissions
# ==========================================================

from client.auth.permissions import (
    can_access_user_management,
    can_create_user,
    can_edit_user,
    can_change_role,
    can_edit_own_profile,
    can_reset_password,
    can_change_own_password,
    can_delete_user
)


# ==========================================================
# Permission Response
# ==========================================================

def permission_denied():
    """
    Create standard client-side
    permission-denied response.

    Returns:
        dict:
            Failed permission response.
    """

    return {

        "success": False,

        "message":
            "Permission denied."

    }


# ==========================================================
# Request Manager Error Response
# ==========================================================

def request_not_available(function_name):
    """
    Return a standard response when a required
    request-manager function is unavailable.

    Args:
        function_name (str):
            Missing request-manager function.

    Returns:
        dict:
            Failed response.
    """

    return {

        "success": False,

        "message":
            (
                f"Request manager function "
                f"'{function_name}' is not available."
            )

    }


# ==========================================================
# Get Current User
# ==========================================================

def get_current_user():
    """
    Return the currently logged-in user.

    Returns:
        dict or None:
            Current session user.
    """

    return get_session_user()


# ==========================================================
# Get Users
# ==========================================================

def get_users():
    """
    Retrieve users from the server.

    Client-side permission:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.

    The server performs the final
    permission check.

    Returns:
        list:
            User records.
    """

    current_user = get_current_user()


    # ======================================================
    # Check User Management Access
    # ======================================================

    if not can_access_user_management(
        current_user
    ):

        return []


    try:

        response = get_users_request()


        if not response:

            return []


        if response.get(
            "success"
        ):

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
# Get Single User
# ==========================================================

def get_user(user_id):
    """
    Retrieve a single user from the server.

    The server determines whether the current
    user is allowed to view the requested user.

    Args:
        user_id:
            Target user ID.

    Returns:
        dict or None:
            User information.
    """

    current_user = get_current_user()


    # ======================================================
    # Check User Management Access
    # ======================================================

    if not can_access_user_management(
        current_user
    ):

        return None


    if user_id is None:

        return None


    try:

        response = get_user_request(
            user_id
        )


        if not response:

            return None


        if response.get(
            "success"
        ):

            return response.get(
                "user"
            )


        return None


    except Exception as error:

        print(
            "Get user error:",
            error
        )


        return None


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

    Role permissions:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Admin
            Cashier

        Admin:
            Cashier

        Cashier:
            No access.

    The server performs the final
    authorization check.

    Returns:
        dict:
            Server response.
    """

    current_user = get_current_user()


    # ======================================================
    # Validate Creator Permission
    # ======================================================

    if not can_create_user(
        current_user,
        role
    ):

        return permission_denied()


    # ======================================================
    # Validate Required Fields
    # ======================================================

    if not username or not username.strip():

        return {

            "success": False,

            "message":
                "Username is required."

        }


    if not password:

        return {

            "success": False,

            "message":
                "Password is required."

        }


    if not role:

        return {

            "success": False,

            "message":
                "Role is required."

        }


    if not first_name or not str(
        first_name
    ).strip():

        return {

            "success": False,

            "message":
                "First name is required."

        }


    if not last_name or not str(
        last_name
    ).strip():

        return {

            "success": False,

            "message":
                "Last name is required."

        }


    # ======================================================
    # Create User Data
    # ======================================================

    user_data = {

        "username":
            username.strip(),

        "password":
            password,

        "role":
            role,

        "first_name":
            str(first_name).strip(),

        "last_name":
            str(last_name).strip(),

        "phone":
            phone,

        "email":
            email

    }


    # ======================================================
    # Send Request
    # ======================================================

    try:

        return create_user_request(
            user_data
        )


    except Exception as error:

        print(
            "Create user error:",
            error
        )


        return {

            "success": False,

            "message":
                str(error)

        }


# ==========================================================
# Find User
# ==========================================================

def find_user(user_id):
    """
    Find a user in the currently loaded
    user list.

    Args:
        user_id:
            Target user ID.

    Returns:
        dict or None:
            Matching user.
    """

    users = get_users()


    for user in users:

        if user.get(
            "user_id"
        ) == user_id:

            return user


    return None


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
    Update another user's information.

    This function is for administrative
    editing of another user.

    Permission rules:

        System Admin:
            Can edit Default Admin,
            Admin and Cashier.

        Default Admin:
            Can edit Default Admin,
            Admin and Cashier.

        Admin:
            Can edit Admin and Cashier.

        Cashier:
            No access.

    Additional rules:

        - System Admin cannot be edited.
        - A user cannot edit their own account.
        - Changing a role requires can_change_role().
        - Password changes are handled separately.

    Returns:
        dict:
            Server response.
    """

    current_user = get_current_user()


    # ======================================================
    # Retrieve Target User
    # ======================================================

    target_user = find_user(
        user_id
    )


    if not target_user:

        return {

            "success": False,

            "message":
                "User not found."

        }


    # ======================================================
    # Check Edit Permission
    # ======================================================

    if not can_edit_user(
        current_user,
        target_user
    ):

        return permission_denied()


    # ======================================================
    # Check Role Change Permission
    # ======================================================

    current_role = target_user.get(
        "role"
    )


    if role != current_role:

        if not can_change_role(
            current_user,
            target_user,
            role
        ):

            return permission_denied()


    # ======================================================
    # Validate Role
    # ======================================================

    if not role:

        return {

            "success": False,

            "message":
                "Role is required."

        }


    # ======================================================
    # Validate First Name
    # ======================================================

    if not first_name or not str(
        first_name
    ).strip():

        return {

            "success": False,

            "message":
                "First name is required."

        }


    # ======================================================
    # Validate Last Name
    # ======================================================

    if not last_name or not str(
        last_name
    ).strip():

        return {

            "success": False,

            "message":
                "Last name is required."

        }


    # ======================================================
    # Send Update Request
    # ======================================================

    user_data = {

        "user_id":
            user_id,

        "role":
            role,

        "first_name":
            str(first_name).strip(),

        "last_name":
            str(last_name).strip(),

        "phone":
            phone,

        "email":
            email,

        "is_active":
            is_active

    }


    try:

        return update_user_request(
            user_data
        )


    except Exception as error:

        print(
            "Update user error:",
            error
        )


        return {

            "success": False,

            "message":
                str(error)

        }


# ==========================================================
# Update Own Profile
# ==========================================================

def update_own_profile(
    username,
    first_name,
    last_name,
    phone,
    email
):
    """
    Update the currently logged-in user's
    own profile.

    ==========================================================
    Allowed Roles
    ==========================================================

        System Admin       -> Allowed
        Default Admin      -> Allowed
        Admin              -> Allowed
        Cashier            -> Not allowed

    ==========================================================
    Editable Fields
    ==========================================================

        Username
        First Name
        Last Name
        Phone
        Email

    ==========================================================
    Protected Fields
    ==========================================================

        User ID
        Role
        Account Status
        Password

    Role and account status cannot be
    changed through this function.

    The server remains the final
    authorization authority.

    Returns:
        dict:
            Server response.
    """

    current_user = get_current_user()


    # ======================================================
    # Check Own Profile Permission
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
    #     Denied
    # ======================================================

    if not can_edit_own_profile(
        current_user
    ):

        return permission_denied()


    # ======================================================
    # Validate Username
    # ======================================================

    if not username or not str(
        username
    ).strip():

        return {

            "success": False,

            "message":
                "Username is required."

        }


    # ======================================================
    # Validate First Name
    # ======================================================

    if not first_name or not str(
        first_name
    ).strip():

        return {

            "success": False,

            "message":
                "First name is required."

        }


    # ======================================================
    # Validate Last Name
    # ======================================================

    if not last_name or not str(
        last_name
    ).strip():

        return {

            "success": False,

            "message":
                "Last name is required."

        }


    # ======================================================
    # Prepare Profile Data
    #
    # Only profile fields are sent.
    #
    # No:
    #
    #     user_id
    #     role
    #     is_active
    #     password
    #
    # are accepted here.
    # ======================================================

    profile_data = {

        "username":
            str(username).strip(),

        "first_name":
            str(first_name).strip(),

        "last_name":
            str(last_name).strip(),

        "phone":
            phone,

        "email":
            email

    }


    # ======================================================
    # Send Request
    # ======================================================

    try:

        return update_my_profile_request(
            profile_data
        )


    except Exception as error:

        print(
            "Update own profile error:",
            error
        )


        return {

            "success": False,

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
    Reset another user's password.

    This is an administrative password
    reset operation.

    Permission rules:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Default Admin
            Admin
            Cashier

        Admin:
            Admin
            Cashier

        Cashier:
            No access.

    Own-password changes must use
    change_own_password().

    Returns:
        dict:
            Server response.
    """

    current_user = get_current_user()


    # ======================================================
    # Validate Password
    # ======================================================

    if not new_password:

        return {

            "success": False,

            "message":
                "Password cannot be empty."

        }


    # ======================================================
    # Retrieve Target User
    # ======================================================

    target_user = find_user(
        user_id
    )


    if not target_user:

        return {

            "success": False,

            "message":
                "User not found."

        }


    # ======================================================
    # Check Password Reset Permission
    # ======================================================

    if not can_reset_password(
        current_user,
        target_user
    ):

        return permission_denied()


    # ======================================================
    # Send Password Reset Request
    # ======================================================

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

            "success": False,

            "message":
                str(error)

        }


# ==========================================================
# Change Own Password
# ==========================================================

def change_own_password(
    current_password,
    new_password
):
    """
    Change the currently logged-in user's
    own password.

    ==========================================================
    Allowed Roles
    ==========================================================

        System Admin       -> Allowed
        Default Admin      -> Allowed
        Admin              -> Allowed
        Cashier            -> Not allowed

    The server verifies the current password
    before changing the password.

    Returns:
        dict:
            Server response.
    """

    current_user = get_current_user()


    # ======================================================
    # Check Own Password Permission
    # ======================================================

    if not can_change_own_password(
        current_user
    ):

        return permission_denied()


    # ======================================================
    # Validate Current Password
    # ======================================================

    if not current_password:

        return {

            "success": False,

            "message":
                "Current password is required."

        }


    # ======================================================
    # Validate New Password
    # ======================================================

    if not new_password:

        return {

            "success": False,

            "message":
                "New password is required."

        }


    # ======================================================
    # Prevent Same Password
    # ======================================================

    if current_password == new_password:

        return {

            "success": False,

            "message":
                (
                    "New password must be different "
                    "from the current password."
                )

        }


    # ======================================================
    # Send Own Password Change Request
    # ======================================================

    try:

        return change_my_password_request(

            current_password,

            new_password

        )


    except Exception as error:

        print(
            "Change own password error:",
            error
        )


        return {

            "success": False,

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
    Activate or deactivate another user's
    account.

    Account status is treated as an
    administrative edit operation.

    Permission rules:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Default Admin
            Admin
            Cashier

        Admin:
            Admin
            Cashier

        Cashier:
            No access.

    System Admin account cannot be modified.

    Returns:
        dict:
            Server response.
    """

    current_user = get_current_user()


    # ======================================================
    # Retrieve Target User
    # ======================================================

    target_user = find_user(
        user_id
    )


    if not target_user:

        return {

            "success": False,

            "message":
                "User not found."

        }


    # ======================================================
    # Check Edit Permission
    # ======================================================

    if not can_edit_user(
        current_user,
        target_user
    ):

        return permission_denied()


    # ======================================================
    # Toggle Status
    # ======================================================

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

            "success": False,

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
    Delete a user account.

    Permission rules:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Admin
            Cashier

        Admin:
            Cashier

        Cashier:
            No access.

    Restrictions:

        - System Admin account cannot be deleted.
        - Users cannot delete their own accounts.

    Returns:
        dict:
            Server response.
    """

    current_user = get_current_user()


    # ======================================================
    # Retrieve Target User
    # ======================================================

    target_user = find_user(
        user_id
    )


    if not target_user:

        return {

            "success": False,

            "message":
                "User not found."

        }


    # ======================================================
    # Check Delete Permission
    # ======================================================

    if not can_delete_user(
        current_user,
        target_user
    ):

        return permission_denied()


    # ======================================================
    # Delete User
    # ======================================================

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

            "success": False,

            "message":
                str(error)

        }