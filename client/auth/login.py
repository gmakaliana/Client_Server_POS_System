"""
GeoMaka POS Client Login

File:
client/auth/login.py

Purpose:
Handle client authentication.

Responsibilities:

- Send login credentials to server.
- Process authentication response.
- Create client session.
- Clear session on logout.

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

    Returns:

        dict:
            Authenticated user.

        "inactive":
            Disabled account.

        None:
            Login failed.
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

                "action":
                    "login",


                "username":
                    username,


                "password":
                    password

            }

        )



        if not response:


            return None



        # ==================================================
        # Handle New Response Format
        # ==================================================

        if response.get(
            "message"
        ) == "Account inactive.":


            return "inactive"



        if not response.get(
            "success"
        ):


            return None



        # ==================================================
        # Get User Data
        # ==================================================

        user = response.get(
            "user"
        )



        if not user:


            return None



        # ==================================================
        # Create Session
        # ==================================================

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