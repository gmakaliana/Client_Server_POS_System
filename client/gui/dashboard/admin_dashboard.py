"""
GeoMaka POS Admin Dashboard

File:
client/gui/dashboard/admin_dashboard.py

Purpose:
Provide the main dashboard interface
for GeoMaka POS administrative users.

Responsibilities:

- Display admin dashboard.
- Display available modules.
- Check UI permissions.
- Open management windows.
- Handle logout process.
- Apply role-based access control.
- Prevent Cashier access to Admin Dashboard.

Security:
Client-side permissions control GUI visibility
and usability only.

The GeoMaka POS Server remains the final
security authority.

Company:
GeoMaka Technologies
"""

import tkinter as tk


# ==========================================================
# Session
# ==========================================================

from client.auth.session import (
    get_session_user,
    clear_session
)


# ==========================================================
# Client UI Permissions
# ==========================================================

from client.auth.permissions import (
    can_access_admin_dashboard,
    can_access_user_management,
    can_manage_products,
    can_manage_suppliers,
    can_manage_inventory,
    can_manage_expenses,
    can_manage_reports,
    can_manage_settings,
    can_manage_sales
)


# ==========================================================
# Network
# ==========================================================

from client.network.request_manager import (
    send_logout_request
)


# ==========================================================
# Utilities
# ==========================================================

from client.utils.gui_theme import (
    apply_theme
)

from client.utils.window_utils import (
    center_window,
    disable_resize,
    focus_window,
    ask_confirmation,
    show_info,
    show_error
)


# ==========================================================
# Open Dashboard
# ==========================================================

def open_admin_dashboard(
    parent,
    on_logout=None
):
    """
    Open Admin Dashboard.

    Only System Admin, Default Admin and Admin
    may access the administrative dashboard.

    Cashier users are denied access.
    """

    # ======================================================
    # Get Current User
    # ======================================================

    current_user = get_session_user()


    # ======================================================
    # Session Validation
    # ======================================================

    if not current_user:

        show_error(
            "Session Error",
            "No logged-in user.",
            parent
        )

        return None


    # ======================================================
    # Dashboard Permission
    # ======================================================

    if not can_access_admin_dashboard(
        current_user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to access the Admin Dashboard.",
            parent
        )

        return None


    # ======================================================
    # Create Dashboard Window
    # ======================================================

    window = tk.Toplevel(
        parent
    )


    window.title(
        "GeoMaka POS - Admin Dashboard"
    )


    center_window(
        window,
        900,
        650
    )


    disable_resize(
        window
    )


    apply_theme(
        window
    )


    # ======================================================
    # Store Session User
    # ======================================================

    window.current_user = current_user


    # ======================================================
    # Window Close
    # ======================================================

    window.protocol(

        "WM_DELETE_WINDOW",

        lambda:
            logout(
                window,
                on_logout
            )

    )


    # ======================================================
    # Create Interface
    # ======================================================

    create_interface(

        window,

        on_logout

    )


    focus_window(
        window
    )


    return window


# ==========================================================
# Create Interface
# ==========================================================

def create_interface(
    window,
    on_logout
):
    """
    Create dashboard widgets.

    Dashboard buttons are displayed according
    to the current user's permissions.
    """

    user = get_session_user()


    # ======================================================
    # Validate Session
    # ======================================================

    if not user:

        show_error(
            "Session Error",
            "No logged-in user.",
            window
        )

        return


    # ======================================================
    # Validate Admin Dashboard Access
    # ======================================================

    if not can_access_admin_dashboard(
        user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to access the Admin Dashboard.",
            window
        )

        window.destroy()

        return


    # ======================================================
    # Dashboard Title
    # ======================================================

    title = tk.Label(

        window,

        text="GeoMaka POS\nADMIN DASHBOARD",

        font=(

            "Arial",

            22,

            "bold"

        )

    )


    title.pack(
        pady=25
    )


    # ======================================================
    # Welcome Message
    # ======================================================

    welcome = tk.Label(

        window,

        text=(

            f"Welcome: "

            f"{user.get('first_name', '')} "

            f"{user.get('last_name', '')}"

        ),

        font=(

            "Arial",

            12

        )

    )


    welcome.pack()


    # ======================================================
    # User Role
    # ======================================================

    role_label = tk.Label(

        window,

        text=(

            f"Role: "

            f"{user.get('role', '')}"

        ),

        font=(

            "Arial",

            10

        )

    )


    role_label.pack(
        pady=5
    )


    # ======================================================
    # Button Frame
    # ======================================================

    button_frame = tk.Frame(
        window
    )


    button_frame.pack(
        pady=30
    )


    # ======================================================
    # Configure Grid
    # ======================================================

    for column in range(3):

        button_frame.grid_columnconfigure(

            column,

            weight=1

        )


    width = 18

    height = 2


    # ======================================================
    # ROW 1
    # ======================================================

    # ------------------------------------------------------
    # Sales
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Sales",

        open_sales,

        0,

        0,

        width,

        height,

        can_manage_sales(user)

    )


    # ------------------------------------------------------
    # Products
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Products",

        open_products,

        0,

        1,

        width,

        height,

        can_manage_products(user)

    )


    # ------------------------------------------------------
    # Suppliers
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Suppliers",

        open_suppliers,

        0,

        2,

        width,

        height,

        can_manage_suppliers(user)

    )


    # ======================================================
    # ROW 2
    # ======================================================

    # ------------------------------------------------------
    # Inventory
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Inventory",

        open_inventory,

        1,

        0,

        width,

        height,

        can_manage_inventory(user)

    )


    # ------------------------------------------------------
    # User Management
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Users",

        lambda:
            open_users(window),

        1,

        1,

        width,

        height,

        can_access_user_management(user)

    )


    # ------------------------------------------------------
    # Expenses
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Expenses",

        open_expenses,

        1,

        2,

        width,

        height,

        can_manage_expenses(user)

    )


    # ======================================================
    # ROW 3
    # ======================================================

    # ------------------------------------------------------
    # Reports
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Reports",

        open_reports,

        2,

        0,

        width,

        height,

        can_manage_reports(user)

    )


    # ------------------------------------------------------
    # Settings
    # ------------------------------------------------------

    create_button(

        button_frame,

        "Settings",

        open_settings,

        2,

        1,

        width,

        height,

        can_manage_settings(user)

    )


    # ------------------------------------------------------
    # Audit Logs
    # ------------------------------------------------------

    #
    # Audit Logs are currently not assigned a separate
    # permission function in the established permission
    # matrix.
    #
    # Therefore the dashboard only exposes Audit Logs
    # to administrative users.
    #
    # The server remains responsible for final validation.
    #

    create_button(

        button_frame,

        "Audit Logs",

        open_audit_logs,

        2,

        2,

        width,

        height,

        True

    )


    # ======================================================
    # Logout
    # ======================================================

    logout_button = tk.Button(

        window,

        text="LOGOUT",

        width=25,

        height=2,

        font=(

            "Arial",

            11,

            "bold"

        ),

        command=lambda:

            logout(

                window,

                on_logout

            )

    )


    logout_button.pack(
        pady=25
    )


# ==========================================================
# Create Button
# ==========================================================

def create_button(
    parent,
    text,
    command,
    row,
    column,
    width,
    height,
    allowed=True
):
    """
    Create a dashboard button only when
    permission is granted.

    If the user does not have permission,
    the button is not displayed.
    """

    if not allowed:

        return


    button = tk.Button(

        parent,

        text=text,

        width=width,

        height=height,

        font=(

            "Arial",

            11,

            "bold"

        ),

        command=command

    )


    button.grid(

        row=row,

        column=column,

        padx=15,

        pady=15

    )


# ==========================================================
# Logout
# ==========================================================

def logout(
    window,
    on_logout=None
):
    """
    Logout the currently authenticated user.

    The server logout request is attempted first.
    The local client session is then cleared.
    """

    # ======================================================
    # Confirmation
    # ======================================================

    result = ask_confirmation(

        "Logout",

        "Are you sure you want to logout?",

        window

    )


    if not result:

        return


    # ======================================================
    # Send Server Logout Request
    # ======================================================

    try:

        send_logout_request()


    except Exception as error:

        print(

            "Logout request error:",

            error

        )


    # ======================================================
    # Clear Local Session
    # ======================================================

    clear_session()


    # ======================================================
    # Close Dashboard
    # ======================================================

    window.destroy()


    # ======================================================
    # Return to Login
    # ======================================================

    if on_logout:

        on_logout()


# ==========================================================
# Module Open Functions
# ==========================================================

def open_sales():
    """
    Open Sales module.
    """

    show_info(

        "Sales",

        "Sales module will open here."

    )


# ==========================================================
# Products
# ==========================================================

def open_products():
    """
    Open Products module.
    """

    show_info(

        "Products",

        "Product management will open here."

    )


# ==========================================================
# Suppliers
# ==========================================================

def open_suppliers():
    """
    Open Suppliers module.
    """

    show_info(

        "Suppliers",

        "Supplier management will open here."

    )


# ==========================================================
# Inventory
# ==========================================================

def open_inventory():
    """
    Open Inventory module.
    """

    show_info(

        "Inventory",

        "Inventory management will open here."

    )


# ==========================================================
# Users
# ==========================================================

def open_users(parent):
    """
    Open User Management window.

    User Management performs its own
    permission validation.
    """

    from client.gui.users.user_management_window import (
        open_user_management_window
    )


    open_user_management_window(
        parent
    )


# ==========================================================
# Expenses
# ==========================================================

def open_expenses():
    """
    Open Expenses module.
    """

    show_info(

        "Expenses",

        "Expense management will open here."

    )


# ==========================================================
# Reports
# ==========================================================

def open_reports():
    """
    Open Reports module.
    """

    show_info(

        "Reports",

        "Reports module will open here."

    )


# ==========================================================
# Settings
# ==========================================================

def open_settings():
    """
    Open Settings module.
    """

    show_info(

        "Settings",

        "Settings module will open here."

    )


# ==========================================================
# Audit Logs
# ==========================================================

def open_audit_logs():
    """
    Open Audit Logs module.
    """

    show_info(

        "Audit Logs",

        "Audit logs module will open here."

    )