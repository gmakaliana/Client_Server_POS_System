"""
GeoMaka POS User Service

File:
    server/modules/users/user_service.py

Purpose:
    Provide business logic for user management.

Responsibilities:
    - Create users.
    - Retrieve users.
    - Update users.
    - Delete users.
    - Activate users.
    - Deactivate users.
    - Reset passwords.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    execute_query,
    fetch_query
)


from server.auth.password_utils import (
    hash_password
)





# ==========================================================
# Get All Users
# ==========================================================

def get_all_users():

    """
    Retrieve all system users.
    """

    users = fetch_query(

        """

        SELECT

            user_id,

            full_name,

            username,

            role,

            phone_number,

            email,

            is_active,

            must_change_password,

            created_at


        FROM users


        ORDER BY full_name

        """

    )


    return users





# ==========================================================
# Get User By ID
# ==========================================================

def get_user_by_id(
        user_id
):

    """
    Retrieve one user.
    """

    users = fetch_query(

        """

        SELECT

            user_id,

            full_name,

            username,

            role,

            phone_number,

            email,

            is_active,

            must_change_password,

            created_at


        FROM users


        WHERE user_id=%s

        """,

        (

            user_id,

        )

    )


    if users:

        return users[0]


    return None





# ==========================================================
# Create User
# ==========================================================

def create_user(

        full_name,

        username,

        password,

        role,

        phone_number,

        email

):

    """
    Create new user.
    """


    existing = fetch_query(

        """

        SELECT user_id

        FROM users

        WHERE username=%s

        """,

        (

            username,

        )

    )


    if existing:

        return False, "Username already exists."



    execute_query(

        """

        INSERT INTO users

        (

            full_name,

            username,

            password_hash,

            role,

            phone_number,

            email,

            must_change_password,

            is_active

        )

        VALUES

        (%s,%s,%s,%s,%s,%s,%s,%s)

        """,

        (

            full_name,

            username,

            hash_password(password),

            role,

            phone_number,

            email,

            True,

            True

        )

    )


    return True, "User created successfully."





# ==========================================================
# Update User
# ==========================================================

def update_user(

        user_id,

        full_name,

        role,

        phone_number,

        email

):

    """
    Update user information.
    """


    execute_query(

        """

        UPDATE users

        SET

            full_name=%s,

            role=%s,

            phone_number=%s,

            email=%s


        WHERE user_id=%s

        """,

        (

            full_name,

            role,

            phone_number,

            email,

            user_id

        )

    )


    return True, "User updated successfully."





# ==========================================================
# Activate User
# ==========================================================

def activate_user(
        user_id
):

    """
    Activate user account.
    """


    execute_query(

        """

        UPDATE users

        SET is_active=TRUE

        WHERE user_id=%s

        """,

        (

            user_id,

        )

    )


    return True, "User activated."





# ==========================================================
# Deactivate User
# ==========================================================

def deactivate_user(
        user_id
):

    """
    Deactivate user account.
    """


    execute_query(

        """

        UPDATE users

        SET is_active=FALSE

        WHERE user_id=%s

        """,

        (

            user_id,

        )

    )


    return True, "User deactivated."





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


    execute_query(

        """

        UPDATE users

        SET

            password_hash=%s,

            must_change_password=TRUE


        WHERE user_id=%s

        """,

        (

            hash_password(

                new_password

            ),

            user_id

        )

    )


    return True, "Password reset successfully."





# ==========================================================
# Delete User
# ==========================================================

def delete_user(
        user_id
):

    """
    Delete user.
    """


    execute_query(

        """

        DELETE FROM users

        WHERE user_id=%s

        """,

        (

            user_id,

        )

    )


    return True, "User deleted."