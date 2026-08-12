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
- Control user management permissions.
- Control own-profile permissions.
- Control individual own-profile fields.
- Control own-password permissions.
- Control expense permissions.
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
    Return the current user's role.

    Args:
        user (dict):
            User information.

    Returns:
        str or None:
            User role.
    """

    if not user:
        return None

    return user.get(
        "role"
    )


# ==========================================================

def is_valid_role(role):
    """
    Check whether a role is valid.

    Args:
        role (str):
            Role name.

    Returns:
        bool:
            True if the role is valid.
    """

    return role in VALID_ROLES


# ==========================================================

def is_system_admin(user):
    """
    Check whether the user is System Admin.
    """

    return get_role(
        user
    ) == SYSTEM_ADMIN


# ==========================================================

def is_default_admin(user):
    """
    Check whether the user is Default Admin.
    """

    return get_role(
        user
    ) == DEFAULT_ADMIN


# ==========================================================

def is_admin(user):
    """
    Check whether the user is Admin.
    """

    return get_role(
        user
    ) == ADMIN


# ==========================================================

def is_cashier(user):
    """
    Check whether the user is Cashier.
    """

    return get_role(
        user
    ) == CASHIER


# ==========================================================
# AUTHENTICATED USER CHECK
# ==========================================================

def is_authenticated(user):
    """
    Check whether a valid authenticated user
    object is available.

    Client-side helper only.

    The server remains responsible for
    actual authentication and authorization.
    """

    if not user:
        return False

    user_id = user.get(
        "user_id"
    )

    role = user.get(
        "role"
    )

    if user_id is None:
        return False

    return is_valid_role(
        role
    )


# ==========================================================
# ADMINISTRATOR CHECK
# ==========================================================

def is_administrator(user):
    """
    Check whether the user is an administrator.

    Includes:

        System Admin
        Default Admin
        Admin
    """

    if not is_authenticated(
        user
    ):
        return False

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
    """
    Check access to the Admin Dashboard.

    Allowed:

        System Admin
        Default Admin
        Admin
    """

    return is_administrator(
        user
    )


# ==========================================================

def can_access_cashier_dashboard(user):
    """
    Check access to the Cashier Dashboard.

    Allowed:

        Cashier
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_cashier(
        user
    )


# ==========================================================
# USER MANAGEMENT ACCESS
# ==========================================================

def can_access_user_management(user):
    """
    Check access to User Management.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return is_administrator(
        user
    )


# ==========================================================
# COMPATIBILITY ALIAS
# ==========================================================

def can_manage_users(user):
    """
    Compatibility alias for User Management.

    Equivalent to:

        can_access_user_management()
    """

    return can_access_user_management(
        user
    )


# ==========================================================

def can_view_users(user):
    """
    Check whether the user can view the
    User Management module.

    Allowed:

        System Admin
        Default Admin
        Admin
    """

    return can_access_user_management(
        user
    )


# ==========================================================
# USER VISIBILITY
# ==========================================================

def can_view_user(
    viewer,
    target_role
):
    """
    Check whether a user can view another
    user's account.

    Rules:

        System Admin:
            Can view all users.

        Default Admin:
            Can view all users except System Admin.

        Admin:
            Can view Admin and Cashier.

        Cashier:
            Cannot view users.
    """

    if not is_authenticated(
        viewer
    ):
        return False

    if not is_valid_role(
        target_role
    ):
        return False

    # ------------------------------------------------------
    # System Admin
    # ------------------------------------------------------

    if is_system_admin(
        viewer
    ):
        return True

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        viewer
    ):
        return target_role != SYSTEM_ADMIN

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        viewer
    ):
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
    """
    Check whether a user can create
    another user.

    Rules:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Admin
            Cashier

        Admin:
            Cashier

        Cashier:
            None
    """

    if not is_authenticated(
        creator
    ):
        return False

    if not is_valid_role(
        new_role
    ):
        return False

    # ------------------------------------------------------
    # System Admin
    # ------------------------------------------------------

    if is_system_admin(
        creator
    ):
        return new_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        creator
    ):
        return new_role in [

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        creator
    ):
        return new_role == CASHIER

    return False


# ==========================================================
# EDIT OWN PROFILE
# ==========================================================

def can_edit_own_profile(user):
    """
    Check whether a user can edit their own profile.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        Not allowed.

    Own profile fields covered by this permission:

        - Username
        - First Name
        - Last Name
        - Phone
        - Email

    This permission does NOT allow:

        - Role changes
        - Account status changes
        - Editing another user
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_administrator(
        user
    )


# ==========================================================
# EDIT OWN USERNAME
# ==========================================================

def can_edit_own_username(user):
    """
    Check whether a user can edit their own username.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No permission.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# EDIT OWN FIRST NAME
# ==========================================================

def can_edit_own_first_name(user):
    """
    Check whether a user can edit their own first name.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No permission.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# EDIT OWN LAST NAME
# ==========================================================

def can_edit_own_last_name(user):
    """
    Check whether a user can edit their own last name.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No permission.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# EDIT OWN PHONE
# ==========================================================

def can_edit_own_phone(user):
    """
    Check whether a user can edit their own phone number.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No permission.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# EDIT OWN EMAIL
# ==========================================================

def can_edit_own_email(user):
    """
    Check whether a user can edit their own email.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No permission.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# OWN PASSWORD
# ==========================================================

def can_change_own_password(user):
    """
    Check whether a user can change their own password.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.

    This permission applies only to the currently
    authenticated user's own password.

    It does not grant permission to change
    another user's password.
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_administrator(
        user
    )


# ==========================================================
# RESET OWN PASSWORD
# ==========================================================

def can_reset_own_password(user):
    """
    Compatibility alias for resetting/changing
    the authenticated user's own password.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.

    Equivalent to:

        can_change_own_password()
    """

    return can_change_own_password(
        user
    )


# ==========================================================
# EDIT USERS
# ==========================================================

def can_edit_user(
    editor,
    target_user
):
    """
    Check whether a user can edit another
    user's information.

    Self-editing is handled separately by:

        can_edit_own_profile()

    Rules for editing OTHER users:

        System Admin:
            Can edit Default Admin,
            Admin and Cashier.

        Default Admin:
            Can edit Default Admin,
            Admin and Cashier.

        Admin:
            Can edit Admin and Cashier.

        Cashier:
            Cannot edit users.

    Restrictions:

        - System Admin cannot be edited.
        - User cannot edit their own account
          through this function.
    """

    if not is_authenticated(
        editor
    ):
        return False

    if not target_user:
        return False

    target_role = target_user.get(
        "role"
    )

    if not is_valid_role(
        target_role
    ):
        return False

    # ------------------------------------------------------
    # System Admin account is protected.
    # ------------------------------------------------------

    if target_role == SYSTEM_ADMIN:
        return False

    # ------------------------------------------------------
    # Self-editing is handled separately.
    # ------------------------------------------------------

    if (

        editor.get(
            "user_id"
        )

        ==

        target_user.get(
            "user_id"
        )

    ):
        return False

    # ------------------------------------------------------
    # System Admin
    # ------------------------------------------------------

    if is_system_admin(
        editor
    ):
        return True

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        editor
    ):
        return target_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        editor
    ):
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
    """
    Check whether a user can delete
    another user.

    Rules:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Admin
            Cashier

        Admin:
            Cashier

        Cashier:
            None

    Restrictions:

        - System Admin cannot be deleted.
        - User cannot delete themselves.
    """

    if not is_authenticated(
        deleter
    ):
        return False

    if not target_user:
        return False

    target_role = target_user.get(
        "role"
    )

    if not is_valid_role(
        target_role
    ):
        return False

    # ------------------------------------------------------
    # System Admin cannot be deleted.
    # ------------------------------------------------------

    if target_role == SYSTEM_ADMIN:
        return False

    # ------------------------------------------------------
    # User cannot delete themselves.
    # ------------------------------------------------------

    if (

        deleter.get(
            "user_id"
        )

        ==

        target_user.get(
            "user_id"
        )

    ):
        return False

    # ------------------------------------------------------
    # System Admin
    # ------------------------------------------------------

    if is_system_admin(
        deleter
    ):
        return target_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        deleter
    ):
        return target_role in [

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        deleter
    ):
        return target_role == CASHIER

    return False


# ==========================================================
# PASSWORD RESET
# ==========================================================

def can_reset_password(
    resetter,
    target_user
):
    """
    Check whether a user can reset
    another user's password.

    Own-password reset:

        System Admin:
            Allowed.

        Default Admin:
            Allowed.

        Admin:
            Allowed.

        Cashier:
            Not allowed.

    Other-user password reset:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Default Admin
            Admin
            Cashier

        Admin:
            Admin
            Cashier

        Cashier:
            None.
    """

    if not is_authenticated(
        resetter
    ):
        return False

    if not target_user:
        return False

    target_role = target_user.get(
        "role"
    )

    if not is_valid_role(
        target_role
    ):
        return False

    resetter_id = resetter.get(
        "user_id"
    )

    target_id = target_user.get(
        "user_id"
    )

    # ------------------------------------------------------
    # Own Password
    # ------------------------------------------------------

    if resetter_id == target_id:

        return can_change_own_password(
            resetter
        )

    # ------------------------------------------------------
    # System Admin account
    # ------------------------------------------------------

    if target_role == SYSTEM_ADMIN:
        return False

    # ------------------------------------------------------
    # System Admin
    # ------------------------------------------------------

    if is_system_admin(
        resetter
    ):
        return True

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        resetter
    ):
        return target_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        resetter
    ):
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
    """
    Check whether a user can change another
    user's role.

    Rules:

        System Admin:
            Can change Default Admin, Admin
            and Cashier to Default Admin,
            Admin or Cashier.

        Default Admin:
            Cannot change Default Admin.
            Can change Admin/Cashier to
            Admin/Cashier.

        Admin:
            Cannot change Admin.
            Can change Cashier to Cashier only.

        Cashier:
            Cannot change roles.

    Restrictions:

        - System Admin cannot be changed.
        - User cannot change their own role.
    """

    if not is_authenticated(
        editor
    ):
        return False

    if not target_user:
        return False

    target_role = target_user.get(
        "role"
    )

    if not is_valid_role(
        target_role
    ):
        return False

    if not is_valid_role(
        new_role
    ):
        return False

    # ------------------------------------------------------
    # System Admin cannot be modified.
    # ------------------------------------------------------

    if target_role == SYSTEM_ADMIN:
        return False

    # ------------------------------------------------------
    # User cannot change own role.
    # ------------------------------------------------------

    if (

        editor.get(
            "user_id"
        )

        ==

        target_user.get(
            "user_id"
        )

    ):
        return False

    # ------------------------------------------------------
    # System Admin
    # ------------------------------------------------------

    if is_system_admin(
        editor
    ):
        return new_role in [

            DEFAULT_ADMIN,

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        editor
    ):

        if target_role == DEFAULT_ADMIN:
            return False

        return new_role in [

            ADMIN,

            CASHIER

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        editor
    ):

        if target_role == ADMIN:
            return False

        return new_role == CASHIER

    return False


# ==========================================================
# SETTINGS
# ==========================================================

def can_manage_settings(user):
    """
    Check whether a user can manage settings.

    Allowed:

        System Admin
        Default Admin
    """

    if not is_authenticated(
        user
    ):
        return False

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

    )


# ==========================================================
# AUDIT LOGS
# ==========================================================

def can_view_audit_logs(user):
    """
    Check whether a user can view audit logs.

    Allowed:

        System Admin
        Default Admin
    """

    if not is_authenticated(
        user
    ):
        return False

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

    )


# ==========================================================
# PRODUCTS
# ==========================================================

def can_manage_products(user):
    """
    Check whether a user can manage products.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_administrator(
        user
    )


# ==========================================================
# SUPPLIERS
# ==========================================================

def can_manage_suppliers(user):
    """
    Check whether a user can manage suppliers.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_administrator(
        user
    )


# ==========================================================
# INVENTORY
# ==========================================================

def can_manage_inventory(user):
    """
    Check whether a user can manage inventory.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_administrator(
        user
    )


# ==========================================================
# EXPENSE ACCESS
# ==========================================================

def can_access_expenses(user):
    """
    Check whether a user can access Expenses.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_administrator(
        user
    )


# ==========================================================
# EXPENSE MANAGEMENT
# ==========================================================

def can_manage_expenses(user):
    """
    Check whether a user can manage expenses.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_access_expenses(
        user
    )


# ==========================================================
# ADD EXPENSE
# ==========================================================

def can_add_expense(user):
    """
    Check whether a user can add expenses.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_access_expenses(
        user
    )


# ==========================================================
# EDIT EXPENSE
# ==========================================================

def can_edit_expense(user):
    """
    Check whether a user can edit expenses.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_access_expenses(
        user
    )


# ==========================================================
# DELETE EXPENSE
# ==========================================================

def can_delete_expense(user):
    """
    Check whether a user can delete expenses.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_access_expenses(
        user
    )


# ==========================================================
# REPORTS
# ==========================================================

def can_manage_reports(user):
    """
    Check whether a user can manage reports.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    if not is_authenticated(
        user
    ):
        return False

    return is_administrator(
        user
    )


# ==========================================================

def can_view_reports(user):
    """
    Check whether an authenticated user can
    view reports.

    Kept as a separate helper for compatibility
    with report modules.
    """

    return is_authenticated(
        user
    )


# ==========================================================
# SALES
# ==========================================================

def can_manage_sales(user):
    """
    Check whether a user can manage/access sales.

    Allowed:

        System Admin
        Default Admin
        Admin
        Cashier

    All authenticated roles may access Sales.
    """

    return is_authenticated(
        user
    )


# ==========================================================

def can_make_sales(user):
    """
    Check whether a user can make sales.

    Allowed:

        System Admin
        Default Admin
        Admin
        Cashier
    """

    return is_authenticated(
        user
    )
