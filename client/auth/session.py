"""
GeoMaka POS Client Session Management

File:
client/auth/session.py

Purpose:
Manage the currently logged-in user
session on the client application.

Responsibilities:

- Store authenticated user information.
- Retrieve current user.
- Provide session helpers.
- Check login state.
- Clear session during logout.

Company:
GeoMaka Technologies
"""


from datetime import datetime



# ==========================================================
# Current User Storage
# ==========================================================


CURRENT_USER = None



# ==========================================================
# Session Login Time
# ==========================================================


SESSION_TIME = None



# ==========================================================
# Create Session
# ==========================================================

def create_session(
    user
):
    """
    Store authenticated user session.

    Args:

        user(dict):
            User information returned
            from GeoMaka POS Server.

    """



    global CURRENT_USER
    global SESSION_TIME



    if not user:

        return False



    CURRENT_USER = user


    SESSION_TIME = datetime.now()



    return True



# ==========================================================
# Get Current Session User
# ==========================================================

def get_session_user():
    """
    Return current logged-in user.

    Returns:

        dict or None
    """


    return CURRENT_USER



# ==========================================================
# Get Session Time
# ==========================================================

def get_session_time():
    """
    Return login time.
    """

    return SESSION_TIME



# ==========================================================
# Get Current User ID
# ==========================================================

def get_current_user_id():
    """
    Return current user ID.
    """



    if CURRENT_USER:


        return CURRENT_USER.get(
            "user_id"
        )



    return None



# ==========================================================
# Get Current Username
# ==========================================================

def get_current_username():
    """
    Return username.
    """



    if CURRENT_USER:


        return CURRENT_USER.get(
            "username"
        )



    return None



# ==========================================================
# Get Current User Role
# ==========================================================

def get_current_role():
    """
    Return user role.
    """



    if CURRENT_USER:


        return CURRENT_USER.get(
            "role"
        )



    return None



# ==========================================================
# Check Role
# ==========================================================

def has_role(
    role
):
    """
    Check current user role.

    Example:

        has_role("System Admin")

    """



    return get_current_role() == role



# ==========================================================
# Check Login Status
# ==========================================================

def is_logged_in():
    """
    Check whether user is logged in.
    """



    return CURRENT_USER is not None



# ==========================================================
# Get Password Change Status
# ==========================================================

def must_change_password():
    """
    Check if user must change password.

    Used after first login.
    """



    if CURRENT_USER:


        return CURRENT_USER.get(

            "must_change_password",

            False

        )



    return False



# ==========================================================
# Update Session User
# ==========================================================

def update_session_user(
    user_data
):
    """
    Update current user information.

    Used after profile changes.
    """



    global CURRENT_USER



    if CURRENT_USER and user_data:


        CURRENT_USER.update(
            user_data
        )


        return True



    return False



# ==========================================================
# Clear Session
# ==========================================================

def clear_session():
    """
    Remove current user session.
    """



    global CURRENT_USER
    global SESSION_TIME



    CURRENT_USER = None


    SESSION_TIME = None