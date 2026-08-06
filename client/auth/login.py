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
            Network communication object.

    Returns:

        dict:
            Successful authenticated user.

        "inactive":
            User account disabled.

        None:
            Authentication failed.
    """

    try:

        username = username.strip()


        if not username or not password:

            return None



        # ==================================================
        # Send Login Request
        # ==================================================

        response = server_connection.send_request(

            {

                "action": "login",

                "username": username,

                "password": password

            }

        )


        if not response:

            return None



        # ==================================================
        # Handle Account Status
        # ==================================================

        if response.get("status") == "inactive":

            return "inactive"



        if response.get("status") != "success":

            return None



        # ==================================================
        # Create Session
        # ==================================================

        user = response.get("user")



        if not user:

            return None



        create_session(
            user
        )


        return user



    except Exception as error:

        print(
            "Login error:",
            error
        )

        return None





# ==========================================================
# Logout User
# ==========================================================

def logout_user():
    """
    Clear current client session.
    """

    clear_session()