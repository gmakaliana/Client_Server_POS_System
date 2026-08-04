"""
GeoMaka POS Client Logout

File:
    client/auth/logout.py

Purpose:
    Handle user logout from the client application.

Responsibilities:
    - Clear current client session.
    - Prepare logout communication with server.
    - Provide logout status.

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
            Optional connection object used
            to notify server.

    Returns:
        bool:
            True if logout completed.
    """


    current_user = get_session_user()



    # ======================================================
    # Notify Server
    # ======================================================

    if (

        server_connection

        and

        current_user

    ):


        server_connection.send_request(

            {

                "action": "logout",

                "user_id":
                    current_user.get(
                        "user_id"
                    )

            }

        )



    # ======================================================
    # Clear Client Session
    # ======================================================

    clear_session()



    return True





# ==========================================================
# Force Logout
# ==========================================================

def force_logout():
    """
    Clear session without contacting server.

    Used when:
        - Server connection lost.
        - Application closes unexpectedly.
        - Session expires.

    Returns:
        None
    """


    clear_session()