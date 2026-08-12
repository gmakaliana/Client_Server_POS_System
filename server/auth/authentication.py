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
- Validate user role.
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

from server.auth.permissions import (
    is_valid_role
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
            Invalid credentials or authentication failure.
    """

    try:

        # ==================================================
        # Validate Login Input
        # ==================================================

        if not username or not password:
            return None

        username = username.strip()

        if not username:
            return None


        # ==================================================
        # Retrieve User
        # ==================================================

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
        # Validate User Role
        # ==================================================

        if not is_valid_role(
            user["role"]
        ):

            print(
                "Authentication error: "
                f"Invalid role for user '{username}'."
            )

            return None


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
        # Return Authenticated User
        # ==========================================================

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
    Check whether a username already exists.

    Returns:

        True:
            Username exists.

        False:
            Username is available or an error occurred.
    """

    try:

        if not username:
            return False

        username = username.strip()

        if not username:
            return False


        users = fetch_query(

            """

            SELECT

                user_id

            FROM users

            WHERE username = %s

            LIMIT 1

            """,

            (
                username,
            )

        )


        return len(users) > 0


    except Exception as error:

        print(
            "Username check error:",
            error
        )

        return False
    