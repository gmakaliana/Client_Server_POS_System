"""
GeoMaka POS Client Logout

File:
client/auth/logout.py

Purpose:
Handle user logout from the client application.

Responsibilities:

- Notify server about logout.
- Clear client session.
- Provide logout status.
- Handle forced logout.
- Maintain client authentication state.

Company:
GeoMaka Technologies
"""


from client.auth.session import (
    clear_session,
    get_session_user
)



# ==========================================================
# Logout User
# ==========================================================

def logout_user(
    server_connection=None
):
    """
    Logout current user.

    Args:

        server_connection:
            Optional network connection.

    Returns:

        bool:
            True if logout completed.
    """


    try:


        current_user = get_session_user()



        # ==================================================
        # Notify Server
        # ==================================================

        if (

            server_connection

            and

            current_user

        ):


            try:


                response = server_connection.send_request(

                    {

                        "action":
                            "logout"

                    }

                )



                if response:


                    if not response.get(
                        "success",
                        False
                    ):


                        print(

                            "Server logout rejected."

                        )



            except Exception as error:


                print(

                    "Server logout notification failed:",

                    error

                )



        # ==================================================
        # Clear Client Session
        # ==================================================

        clear_session()



        return True



    except Exception as error:


        print(

            "Logout error:",

            error

        )


        return False



# ==========================================================
# Force Logout
# ==========================================================

def force_logout():
    """
    Clear local session immediately.

    Used when:

    - Server connection lost.
    - Session expires.
    - Application closes unexpectedly.
    """


    clear_session()