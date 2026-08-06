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
            Optional client network connection.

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
            and current_user
        ):

            try:

                server_connection.send_request(

                    {

                        "action": "logout",

                        "user_id":
                            current_user.get(
                                "user_id"
                            )

                    }

                )


            except Exception as error:

                print(
                    "Server logout notification failed:",
                    error
                )



        # ==================================================
        # Clear Local Session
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
    - Application closes unexpectedly.
    - Session expires.
    """


    clear_session()