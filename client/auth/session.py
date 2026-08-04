"""
GeoMaka POS Client Session Management

File:
    client/auth/session.py

Purpose:
    Manage the currently logged-in user
    session on the client application.

Responsibilities:
    - Store logged-in user information.
    - Retrieve current user.
    - Clear user session after logout.

Company:
    GeoMaka Technologies
"""



# ==========================================================
# Current User Storage
# ==========================================================

CURRENT_USER = None





# ==========================================================
# Create Session
# ==========================================================

def create_session(user):
    """
    Store authenticated user session.

    Args:
        user (dict):
            User information returned
            from GeoMaka POS Server.

    Returns:
        None
    """

    global CURRENT_USER


    CURRENT_USER = user





# ==========================================================
# Get Current Session User
# ==========================================================

def get_session_user():
    """
    Return currently logged-in user.

    Returns:
        dict or None
    """

    return CURRENT_USER





# ==========================================================
# Get Current User ID
# ==========================================================

def get_current_user_id():
    """
    Return current user ID.

    Returns:
        int or None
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
    Return current username.

    Returns:
        str or None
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
    Return current user role.

    Returns:
        str or None
    """

    if CURRENT_USER:

        return CURRENT_USER.get(
            "role"
        )


    return None





# ==========================================================
# Check Login Status
# ==========================================================

def is_logged_in():
    """
    Check whether a user is logged in.

    Returns:
        bool
    """

    return CURRENT_USER is not None





# ==========================================================
# Clear Session
# ==========================================================

def clear_session():
    """
    Remove current user session.

    Returns:
        None
    """

    global CURRENT_USER


    CURRENT_USER = None