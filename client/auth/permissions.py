"""
GeoMaka POS Permissions

File:
    client/auth/permissions.py

Purpose:
    Handle role-based access control.

Responsibilities:
    - Check user permissions.
    - Control dashboard module access.

Company:
    GeoMaka Technologies
"""





# ==========================================================
# Check User Role
# ==========================================================

def is_admin(user):

    """
    Check if user is Admin.
    """


    if not user:

        return False



    return user.get(
        "role"
    ) == "Admin"







def is_cashier(user):

    """
    Check if user is Cashier.
    """


    if not user:

        return False



    return user.get(
        "role"
    ) == "Cashier"







# ==========================================================
# Admin Permissions
# ==========================================================

def can_manage_products(user):

    return is_admin(user)





def can_manage_suppliers(user):

    return is_admin(user)





def can_manage_expenses(user):

    return is_admin(user)





def can_manage_reports(user):

    return is_admin(user)





def can_manage_settings(user):

    return is_admin(user)





def can_view_audit_logs(user):

    return is_admin(user)