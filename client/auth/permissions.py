"""
GeoMaka POS Client Permissions

File:
client/auth/permissions.py

Purpose:
Handle client-side role-based access control (RBAC).

Responsibilities:

- Check user roles.
- Control dashboard access.
- Control GUI module visibility.
- Match server permission rules.

Security Note:
Client permissions only control interface visibility.
The server remains the final security authority.

Company:
GeoMaka Technologies
"""


# ==========================================================
# VALID ROLES
# ==========================================================

SYSTEM_ADMIN = "System Admin"

DEFAULT_ADMIN = "Default Admin"

ADMIN = "Admin"

CASHIER = "Cashier"


VALID_ROLES = [

    SYSTEM_ADMIN,

    DEFAULT_ADMIN,

    ADMIN,

    CASHIER

]


# ==========================================================
# ROLE FUNCTIONS
# ==========================================================

def get_role(user):
    """
    Return current user role.
    """

    if not user:

        return None


    return user.get(
        "role"
    )



def is_valid_role(role):

    return role in VALID_ROLES



def is_system_admin(user):

    return get_role(user) == SYSTEM_ADMIN



def is_default_admin(user):

    return get_role(user) == DEFAULT_ADMIN



def is_admin(user):

    return get_role(user) == ADMIN



def is_cashier(user):

    return get_role(user) == CASHIER



def is_administrator(user):
    """
    Check administrative users.

    Includes:

    - System Admin
    - Default Admin
    - Admin
    """

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

        or

        is_admin(user)

    )



# ==========================================================
# DASHBOARD ACCESS
# ==========================================================

def can_access_admin_dashboard(user):

    return is_administrator(user)



def can_access_cashier_dashboard(user):

    return is_cashier(user)



# ==========================================================
# USER MANAGEMENT
# ==========================================================

def can_access_user_management(user):

    return is_administrator(user)



# Alias used by dashboard modules

def can_manage_users(user):

    return can_access_user_management(user)



def can_view_users(user):

    return is_administrator(user)



def can_view_user(
    viewer,
    target_role
):

    if is_system_admin(viewer):

        return True


    if is_default_admin(viewer):

        return target_role != SYSTEM_ADMIN


    if is_admin(viewer):

        return target_role in [

            ADMIN,

            CASHIER

        ]


    return False



# ==========================================================
# CREATE USERS
# ==========================================================

def can_create_user(
    creator,
    new_role
):

    if not is_valid_role(new_role):

        return False



    if is_system_admin(creator):

        return new_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]



    if is_default_admin(creator):

        return new_role in [

            ADMIN,

            CASHIER

        ]



    if is_admin(creator):

        return new_role == CASHIER



    return False



# ==========================================================
# EDIT USERS
# ==========================================================

def can_edit_user(
    editor,
    target_user
):

    target_role = target_user.get(
        "role"
    )


    if target_role == SYSTEM_ADMIN:

        return False



    if (

        editor.get("user_id")

        ==

        target_user.get("user_id")

    ):

        return False



    if is_system_admin(editor):

        return True



    if is_default_admin(editor):

        return target_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]



    if is_admin(editor):

        return target_role in [

            ADMIN,

            CASHIER

        ]



    return False



# ==========================================================
# DELETE USERS
# ==========================================================

def can_delete_user(
    deleter,
    target_user
):

    target_role = target_user.get(
        "role"
    )


    if target_role == SYSTEM_ADMIN:

        return False



    if is_system_admin(deleter):

        return target_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]



    if is_default_admin(deleter):

        return target_role in [

            ADMIN,

            CASHIER

        ]



    if is_admin(deleter):

        return target_role == CASHIER



    return False



# ==========================================================
# PASSWORD RESET
# ==========================================================

def can_reset_password(
    resetter,
    target_user
):

    target_role = target_user.get(
        "role"
    )


    if target_role == SYSTEM_ADMIN:

        return (

            resetter.get("user_id")

            ==

            target_user.get("user_id")

        )



    if is_system_admin(resetter):

        return True



    if is_default_admin(resetter):

        return target_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]



    if is_admin(resetter):

        return target_role in [

            ADMIN,

            CASHIER

        ]



    return False



# ==========================================================
# ROLE CHANGE
# ==========================================================

def can_change_role(
    editor,
    target_user,
    new_role
):

    target_role = target_user.get(
        "role"
    )


    if not is_valid_role(new_role):

        return False



    if target_role == SYSTEM_ADMIN:

        return False



    if (

        editor.get("user_id")

        ==

        target_user.get("user_id")

    ):

        return False



    if is_system_admin(editor):

        return new_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]



    if is_default_admin(editor):

        return (

            target_role != DEFAULT_ADMIN

            and

            new_role in [

                ADMIN,

                CASHIER

            ]

        )



    if is_admin(editor):

        return (

            target_role != ADMIN

            and

            new_role == CASHIER

        )



    return False



# ==========================================================
# SETTINGS
# ==========================================================

def can_manage_settings(user):

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

    )



# ==========================================================
# AUDIT LOGS
# ==========================================================

def can_view_audit_logs(user):

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

    )



# ==========================================================
# PRODUCTS
# ==========================================================

def can_manage_products(user):

    return (

        user is not None

        and

        not is_cashier(user)

    )



# ==========================================================
# SUPPLIERS
# ==========================================================

def can_manage_suppliers(user):

    return (

        user is not None

        and

        not is_cashier(user)

    )



# ==========================================================
# INVENTORY
# ==========================================================

def can_manage_inventory(user):

    return (

        user is not None

        and

        not is_cashier(user)

    )



# ==========================================================
# EXPENSES
# ==========================================================

def can_manage_expenses(user):

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

        or

        is_admin(user)

    )



# ==========================================================
# REPORTS
# ==========================================================

def can_manage_reports(user):

    return (

        user is not None

        and

        not is_cashier(user)

    )



def can_view_reports(user):

    return user is not None



# ==========================================================
# SALES
# ==========================================================

def can_manage_sales(user):

    return user is not None



def can_make_sales(user):

    return user is not None