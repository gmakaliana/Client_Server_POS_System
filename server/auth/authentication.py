"""
GeoMaka POS Authentication

File:
server/auth/authentication.py

Purpose:
Authenticate users against the
PostgreSQL database.

Responsibilities:

- Verify username.
- Verify password.
- Check account status.
- Update last login.
- Return authenticated user.

Company:
GeoMaka Technologies
"""


from server.database.db import (
    fetch_query,
    execute_query
)


from server.auth.password_utils import (
    verify_password
)



# ==========================================================
# Authenticate User
# ==========================================================

def authenticate_user(
    username,
    password
):
    """
    Authenticate a GeoMaka POS user.

    Returns:

        dict:
            Authenticated user.

        "inactive":
            Account disabled.

        None:
            Invalid credentials.
    """


    try:


        if not username or not password:

            return None



        username = username.strip()



        users = fetch_query(

            """

            SELECT

                user_id,

                username,

                password_hash,

                role,

                first_name,

                last_name,

                phone,

                email,

                must_change_password,

                is_active

            FROM users

            WHERE username = %s

            LIMIT 1

            """,

            (

                username,

            )

        )



        if not users:

            return None



        user = users[0]



        # ==================================================
        # Check Account Status
        # ==================================================

        if not user["is_active"]:

            return "inactive"



        # ==================================================
        # Verify Password
        # ==================================================

        if not verify_password(

            password,

            user["password_hash"]

        ):

            return None



        # ==================================================
        # Update Last Login
        # ==================================================

        execute_query(

            """

            UPDATE users

            SET

                last_login = CURRENT_TIMESTAMP

            WHERE user_id = %s

            """,

            (

                user["user_id"],

            )

        )



        # ==================================================
        # Return User Information
        # ==================================================

        return {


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


            "must_change_password":

                user["must_change_password"],


            "is_active":

                user["is_active"]


        }



    except Exception as error:


        print(

            "Authentication error:",

            error

        )


        return None





# ==========================================================
# Check Username Exists
# ==========================================================

def username_exists(
    username
):
    """
    Check whether username already exists.

    Returns:

        True:
            Username exists.

        False:
            Username available.
    """


    try:


        users = fetch_query(

            """

            SELECT

                user_id

            FROM users

            WHERE username = %s

            LIMIT 1

            """,

            (

                username.strip(),

            )

        )


        return len(users) > 0



    except Exception as error:


        print(

            "Username check error:",

            error

        )


        return False