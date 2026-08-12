"""
GeoMaka POS Permissions System

File:
server/auth/permissions.py

Purpose:
Manage role-based access control (RBAC)
for GeoMaka POS.

Responsibilities:

- Check user roles.
- Control module access.
- Control user management permissions.
- Control own-profile permissions.
- Control own-password permissions.
- Control expense permissions.
- Protect sensitive operations.
- Provide permission helper responses.

Company:
GeoMaka Technologies
"""


# ==========================================================
# VALID ROLES
# ==========================================================

VALID_ROLES = [

    "System Admin",

    "Default Admin",

    "Admin",

    "Cashier"

]


# ==========================================================
# ROLE CHECKS
# ==========================================================

def is_valid_role(role):
    """
    Check if a role exists in GeoMaka POS.

    Args:
        role (str):
            Role name.

    Returns:
        bool:
            True if valid, otherwise False.
    """

    return role in VALID_ROLES


# ==========================================================

def get_role(user):
    """
    Return the role of a user.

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

def is_system_admin(user):
    """
    Check whether the user is System Admin.
    """

    return get_role(
        user
    ) == "System Admin"


# ==========================================================

def is_default_admin(user):
    """
    Check whether the user is Default Admin.
    """

    return get_role(
        user
    ) == "Default Admin"


# ==========================================================

def is_admin(user):
    """
    Check whether the user is Admin.
    """

    return get_role(
        user
    ) == "Admin"


# ==========================================================

def is_cashier(user):
    """
    Check whether the user is Cashier.
    """

    return get_role(
        user
    ) == "Cashier"


# ==========================================================
# AUTHENTICATED USER CHECK
# ==========================================================

def is_authenticated(user):
    """
    Check whether a valid authenticated user object
    is available.

    This does not replace authentication performed
    by the authentication system.

    It is a permission helper used to prevent
    unauthenticated users from accidentally
    receiving permissions.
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
# PERMISSION RESPONSE
# ==========================================================

def permission_denied():
    """
    Standard permission failure response.

    Returns:
        dict:
            Standard permission-denied response.
    """

    return {

        "success": False,

        "message": "Permission denied."

    }


# ==========================================================
# ADMINISTRATOR CHECK
# ==========================================================

def is_administrator(user):
    """
    Check whether a user is an administrator.

    Includes:

        System Admin
        Default Admin
        Admin

    Cashier is not an administrator.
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
# OWN PROFILE MANAGEMENT
# ==========================================================

def can_edit_own_profile(user):
    """
    Check whether a user can edit their own profile.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.

    This permission covers:

        - Username
        - First Name
        - Last Name
        - Phone
        - Email

    It does NOT allow:

        - Role changes
        - Account status changes
        - Editing another user
        - Administrative password resets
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
# OWN USERNAME
# ==========================================================

def can_edit_own_username(user):
    """
    Check whether a user can edit their own username.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# OWN FIRST NAME
# ==========================================================

def can_edit_own_first_name(user):
    """
    Check whether a user can edit their own first name.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# OWN LAST NAME
# ==========================================================

def can_edit_own_last_name(user):
    """
    Check whether a user can edit their own last name.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# OWN PHONE
# ==========================================================

def can_edit_own_phone(user):
    """
    Check whether a user can edit their own phone number.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# OWN EMAIL
# ==========================================================

def can_edit_own_email(user):
    """
    Check whether a user can edit their own email address.

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_edit_own_profile(
        user
    )


# ==========================================================
# OWN PASSWORD MANAGEMENT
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

    It does NOT allow:

        - Changing another user's password.
        - Changing another user's role.
        - Changing account status.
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
# OWN PASSWORD RESET
# ==========================================================

def can_reset_own_password(user):
    """
    Compatibility helper for own-password operations.

    Equivalent to:

        can_change_own_password()

    Allowed:

        System Admin
        Default Admin
        Admin

    Cashier:

        No access.
    """

    return can_change_own_password(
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
    Check whether a user can view another user's account.

    Rules:

        System Admin:
            Can view all users.

        Default Admin:
            Can view all users except System Admin.

        Admin:
            Can view Admin and Cashier users.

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

        return target_role != "System Admin"

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        viewer
    ):

        return target_role in [

            "Admin",

            "Cashier"

        ]

    return False


# ==========================================================
# CREATE USER
# ==========================================================

def can_create_user(
    creator,
    new_role
):
    """
    Check whether a user can create another user.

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

            "Default Admin",

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        creator
    ):

        return new_role in [

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        creator
    ):

        return new_role == "Cashier"

    return False


# ==========================================================
# EDIT USER INFORMATION
# ==========================================================

def can_edit_user(
    editor,
    target_user
):
    """
    Check whether a user can edit another user's information.

    Rules:

        System Admin account cannot be edited.

        A user cannot edit their own account through
        administrative User Management.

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
            Cannot edit users.

    Own-profile editing is handled separately by:

        can_edit_own_profile()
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

    if target_role == "System Admin":

        return False

    # ------------------------------------------------------
    # Prevent self-editing through User Management.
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

            "Default Admin",

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        editor
    ):

        return target_role in [

            "Admin",

            "Cashier"

        ]

    return False


# ==========================================================
# CHANGE USER ROLE
# ==========================================================

def can_change_role(
    editor,
    target_user,
    new_role
):
    """
    Check whether a user can change another user's role.

    Rules:

        System Admin:
            Can change Default Admin, Admin and Cashier
            to Default Admin, Admin or Cashier.

        Default Admin:
            Cannot change Default Admin.
            Can change Admin/Cashier to Admin/Cashier.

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

    if target_role == "System Admin":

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

            "Default Admin",

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        editor
    ):

        if target_role == "Default Admin":

            return False

        return new_role in [

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        editor
    ):

        if target_role == "Admin":

            return False

        return new_role == "Cashier"

    return False


# ==========================================================
# DELETE USER
# ==========================================================

def can_delete_user(
    deleter,
    target_user
):
    """
    Check whether a user can delete another user.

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

    System Admin account:
        Cannot be deleted.

    Own account:
        Cannot be deleted.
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

    if target_role == "System Admin":

        return False

    # ------------------------------------------------------
    # Prevent deleting own account.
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

            "Default Admin",

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Default Admin
    # ------------------------------------------------------

    if is_default_admin(
        deleter
    ):

        return target_role in [

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        deleter
    ):

        return target_role == "Cashier"

    return False


# ==========================================================
# PASSWORD RESET
# ==========================================================

def can_reset_password(
    resetter,
    target_user
):
    """
    Check whether a user can reset another user's password.

    Rules:

        System Admin:
            Can reset Default Admin, Admin and Cashier.

        Default Admin:
            Can reset Default Admin, Admin and Cashier.

        Admin:
            Can reset Admin and Cashier.

        Cashier:
            None.

    System Admin:

        The System Admin account can only be reset by
        the authenticated System Admin themselves.

    This function is for administrative password
    reset operations.

    Own password changes should use:

        can_change_own_password()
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

    # ------------------------------------------------------
    # System Admin account
    #
    # Only the authenticated System Admin can reset
    # their own System Admin password.
    # ------------------------------------------------------

    if target_role == "System Admin":

        return (

            is_system_admin(
                resetter
            )

            and

            resetter.get(
                "user_id"
            )

            ==

            target_user.get(
                "user_id"
            )

        )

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

            "Default Admin",

            "Admin",

            "Cashier"

        ]

    # ------------------------------------------------------
    # Admin
    # ------------------------------------------------------

    if is_admin(
        resetter
    ):

        return target_role in [

            "Admin",

            "Cashier"

        ]

    return False


# ==========================================================
# SETTINGS MANAGEMENT
# ==========================================================

def can_manage_settings(user):
    """
    Check whether a user can manage system settings.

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
# AUDIT LOG ACCESS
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
# PRODUCT MANAGEMENT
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

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

        or

        is_admin(user)

    )


# ==========================================================
# SUPPLIER MANAGEMENT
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

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

        or

        is_admin(user)

    )


# ==========================================================
# INVENTORY MANAGEMENT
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

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

        or

        is_admin(user)

    )


# ==========================================================
# EXPENSE ACCESS
# ==========================================================

def can_access_expenses(user):
    """
    Check whether a user can access the Expenses module.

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

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

        or

        is_admin(user)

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
    Check whether a user can add an expense.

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
    Check whether a user can edit an expense.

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
    Check whether a user can delete an expense.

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
    Check whether a user can access/manage reports.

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

    return (

        is_system_admin(user)

        or

        is_default_admin(user)

        or

        is_admin(user)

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
# MAKE SALES
# ==========================================================

def can_make_sales(user):
    """
    Check whether a user can make a sale.

    Allowed:

        System Admin
        Default Admin
        Admin
        Cashier

    All authenticated roles may make sales.
    """

    return is_authenticated(
        user
    )