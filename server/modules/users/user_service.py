"""
GeoMaka POS User Service

File:
server/modules/users/user_service.py

Purpose:
Provide server-side user management
business logic.

Responsibilities:

- Create users.
- Retrieve users.
- Retrieve single user.
- Update users.
- Reset passwords.
- Toggle account status.
- Delete users.

Company:
GeoMaka Technologies
"""


from server.database.queries import (

    fetch_query,

    execute_query

)


from server.auth.password_utils import (

    hash_password

)



# ==========================================================
# Get All Users
# ==========================================================

def get_users():
    """
    Retrieve all users.
    """


    try:


        query = """

            SELECT

                user_id,

                username,

                role,

                first_name,

                last_name,

                phone,

                email,

                must_change_password,

                is_active,

                last_login,

                created_at

            FROM users

            ORDER BY username;

        """


        users = fetch_query(
            query
        )


        formatted_users = []


        for user in users:


            formatted_users.append(

                {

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


                    "password_status":

                        (
                            "Temporary"

                            if user["must_change_password"]

                            else

                            "Changed"
                        ),


                    "account_status":

                        (
                            "Active"

                            if user["is_active"]

                            else

                            "Inactive"
                        ),


                    "last_login":
                        user["last_login"],


                    "created_date":
                        user["created_at"]

                }

            )


        return formatted_users



    except Exception as error:


        print(
            "Get users error:",
            error
        )


        return []



# ==========================================================
# Get Single User
# ==========================================================

def get_user_by_id(
    user_id
):
    """
    Retrieve one user.
    """


    try:


        users = fetch_query(

            """

            SELECT

                user_id,

                username,

                role,

                first_name,

                last_name,

                phone,

                email,

                is_active

            FROM users

            WHERE user_id = %s

            LIMIT 1

            """,

            (
                user_id,
            )

        )


        if users:

            return users[0]


        return None



    except Exception as error:


        print(
            "Get user by id error:",
            error
        )


        return None



# ==========================================================
# Create User
# ==========================================================

def create_user(
    username,
    password,
    role,
    first_name,
    last_name,
    phone=None,
    email=None
):
    """
    Create new user.
    """


    try:


        password_hash = hash_password(
            password
        )


        execute_query(

            """

            INSERT INTO users

            (

                username,

                password_hash,

                role,

                first_name,

                last_name,

                phone,

                email,

                must_change_password,

                is_active

            )

            VALUES

            (

                %s,%s,%s,%s,%s,%s,%s,

                TRUE,

                TRUE

            )

            """,

            (

                username,

                password_hash,

                role,

                first_name,

                last_name,

                phone,

                email

            )

        )


        return {

            "success": True,

            "message":
                "User created successfully."

        }



    except Exception as error:


        print(
            "Create user error:",
            error
        )


        return {

            "success": False,

            "message":
                str(error)

        }



# ==========================================================
# Update User
# ==========================================================

def update_user(
    user_id,
    role,
    first_name,
    last_name,
    phone,
    email,
    is_active
):
    """
    Update user information.
    """


    try:


        existing = get_user_by_id(
            user_id
        )


        if not existing:


            return {

                "success": False,

                "message":
                    "User not found."

            }



        execute_query(

            """

            UPDATE users

            SET

                role = %s,

                first_name = %s,

                last_name = %s,

                phone = %s,

                email = %s,

                is_active = %s

            WHERE user_id = %s

            """,

            (

                role,

                first_name,

                last_name,

                phone,

                email,

                is_active,

                user_id

            )

        )


        return {

            "success": True,

            "message":
                "User updated successfully."

        }



    except Exception as error:


        print(
            "Update user error:",
            error
        )


        return {

            "success": False,

            "message":
                str(error)

        }



# ==========================================================
# Reset Password
# ==========================================================

def reset_password(
    user_id,
    new_password
):
    """
    Reset user password.
    """


    try:


        if not get_user_by_id(user_id):


            return {

                "success": False,

                "message":
                    "User not found."

            }



        password_hash = hash_password(
            new_password
        )


        execute_query(

            """

            UPDATE users

            SET

                password_hash = %s,

                must_change_password = TRUE,

                last_password_change =
                    CURRENT_TIMESTAMP

            WHERE user_id = %s

            """,

            (

                password_hash,

                user_id

            )

        )


        return {

            "success": True,

            "message":
                "Password reset successfully."

        }



    except Exception as error:


        print(
            "Reset password error:",
            error
        )


        return {

            "success": False,

            "message":
                str(error)

        }



# ==========================================================
# Toggle User Status
# ==========================================================

def toggle_user_status(
    user_id
):
    """
    Activate/deactivate user.
    """


    try:


        if not get_user_by_id(user_id):


            return {

                "success": False,

                "message":
                    "User not found."

            }



        execute_query(

            """

            UPDATE users

            SET

                is_active = NOT is_active

            WHERE user_id = %s

            """,

            (
                user_id,
            )

        )


        return {

            "success": True,

            "message":
                "User status updated."

        }



    except Exception as error:


        print(
            "Toggle status error:",
            error
        )


        return {

            "success": False,

            "message":
                str(error)

        }



# ==========================================================
# Delete User
# ==========================================================

def delete_user(
    user_id
):
    """
    Delete user permanently.
    """


    try:


        if not get_user_by_id(user_id):


            return {

                "success": False,

                "message":
                    "User not found."

            }



        execute_query(

            """

            DELETE FROM users

            WHERE user_id = %s

            """,

            (

                user_id,

            )

        )


        return {

            "success": True,

            "message":
                "User deleted successfully."

        }



    except Exception as error:


        print(
            "Delete user error:",
            error
        )


        return {

            "success": False,

            "message":
                str(error)

        }