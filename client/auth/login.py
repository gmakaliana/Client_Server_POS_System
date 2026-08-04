"""
GeoMaka POS Client Login

File:
    client/auth/login.py

Purpose:
    Handle client login requests.

Responsibilities:
    - Send login credentials to server.
    - Receive authentication response.
    - Create client session.
    - Return login result.

Company:
    GeoMaka Technologies
"""


from client.auth.session import (
    create_session,
    clear_session
)



# ==========================================================
# Login User
# ==========================================================

def login_user(
        username,
        password,
        server_connection
):
    """
    Authenticate user through GeoMaka POS Server.

    Args:
        username (str):
            Login username.

        password (str):
            User password.

        server_connection:
            Client network communication object.

    Returns:

        dict:
            Successful login user.

        "inactive":
            Disabled account.

        None:
            Failed login.
    """


    username = username.strip()



    # ======================================================
    # Send Authentication Request
    # ======================================================

    response = server_connection.send_request(

        {

            "action": "login",

            "username": username,

            "password": password

        }

    )



    # ======================================================
    # Handle Failed Login
    # ======================================================

    if not response:

        return None



    if response.get("status") == "inactive":

        return "inactive"



    if response.get("status") != "success":

        return None



    # ======================================================
    # Create Client Session
    # ======================================================

    user = response.get(
        "user"
    )


    if user:


        create_session(
            user
        )


        return user



    return None





# ==========================================================
# Logout Helper
# ==========================================================

def logout_user():

    """
    Clear client session.

    Returns:
        None
    """

    clear_session()