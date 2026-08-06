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
- Update users.
- Reset passwords.
- Toggle account status.
- Delete users.
- Apply security rules.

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
# Get Users
# ==========================================================

def get_users():
    """
    Retrieve all users.

    Returns:
        list:
            User records.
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

            "Get users service error:",

            error

        )


        return []



# ==========================================================
# Create User
# ==========================================================

def create_user(
    username,
    password,
    role,
    first_name,
    last_name,
    phone,
    email
):
    """
    Create new user.

    Server handles:
    - Password hashing.
    - Default security values.
    """


    try:


        password_hash = hash_password(

            password

        )



        query = """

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

                %s,

                %s,

                %s,

                %s,

                %s,

                %s,

                %s,

                TRUE,

                TRUE

            );

        """



        execute_query(

            query,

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

            "Create user service error:",

            error

        )


        return {

            "success": False,

            "message": str(error)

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
    Update editable user information.
    """


    try:


        query = """

            UPDATE users

            SET

                role = %s,

                first_name = %s,

                last_name = %s,

                phone = %s,

                email = %s,

                is_active = %s

            WHERE user_id = %s;

        """



        execute_query(

            query,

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

            "Update user service error:",

            error

        )


        return {

            "success": False,

            "message": str(error)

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

    Updates:
    - password_hash
    - must_change_password
    - last_password_change
    """


    try:


        password_hash = hash_password(

            new_password

        )



        query = """

            UPDATE users

            SET

                password_hash = %s,

                must_change_password = TRUE,

                last_password_change = CURRENT_TIMESTAMP

            WHERE user_id = %s;

        """



        execute_query(

            query,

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

            "Reset password service error:",

            error

        )


        return {

            "success": False,

            "message": str(error)

        }



# ==========================================================
# Toggle User Status
# ==========================================================

def toggle_user_status(
    user_id
):
    """
    Activate or deactivate user.
    """


    try:


        query = """

            UPDATE users

            SET

                is_active = NOT is_active

            WHERE user_id = %s;

        """



        execute_query(

            query,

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

            "Toggle status service error:",

            error

        )


        return {

            "success": False,

            "message": str(error)

        }



# ==========================================================
# Delete User
# ==========================================================

def delete_user(
    user_id
):
    """
    Delete user.

    Note:
    Later this can be changed to
    soft-delete if audit history
    is required.
    """


    try:


        query = """

            DELETE FROM users

            WHERE user_id = %s;

        """



        execute_query(

            query,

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

            "Delete user service error:",

            error

        )


        return {

            "success": False,

            "message": str(error)

        }