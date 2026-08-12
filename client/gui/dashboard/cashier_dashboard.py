"""
GeoMaka POS Cashier Dashboard

File:
client/gui/dashboard/cashier_dashboard.py

Purpose:
Provide the main dashboard interface
for GeoMaka POS cashiers.

Responsibilities:

- Display cashier dashboard.
- Display logged-in user information.
- Open sales module.
- Check session status.
- Check cashier dashboard permission.
- Handle logout process.
- Manage dashboard lifecycle.

Company:
GeoMaka Technologies
"""

import tkinter as tk


# ==========================================================
# Import Session Management
# ==========================================================

from client.auth.session import (
    get_session_user,
    clear_session
)


# ==========================================================
# Import Permissions
# ==========================================================

from client.auth.permissions import (
    can_access_cashier_dashboard,
    can_manage_sales
)


# ==========================================================
# Import Network
# ==========================================================

from client.network.request_manager import (
    send_logout_request
)


# ==========================================================
# Import Utilities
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
# Open Cashier Dashboard
# ==========================================================

def open_cashier_dashboard(
    parent,
    on_logout=None
):
    """
    Open cashier dashboard.

    Only authenticated Cashier users are allowed
    to use this dashboard.
    """

    user = get_session_user()


    # ======================================================
    # Check Session
    # ======================================================

    if not user:

        show_error(

            "Session Error",

            "No logged-in user.",

            parent

        )

        return None


    # ======================================================
    # Check Cashier Dashboard Permission
    # ======================================================

    if not can_access_cashier_dashboard(user):

        show_error(

            "Access Denied",

            "You do not have permission to access "
            "the Cashier Dashboard.",

            parent

        )

        return None


    # ======================================================
    # Create Window
    # ======================================================

    window = tk.Toplevel(parent)


    window.title(
        "GeoMaka POS - Cashier Dashboard"
    )


    center_window(

        window,

        800,

        550

    )


    disable_resize(
        window
    )


    apply_theme(
        window
    )


    window.protocol(

        "WM_DELETE_WINDOW",

        lambda:

            logout(

                window,

                on_logout

            )

    )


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
    Create cashier dashboard interface.
    """

    user = get_session_user()


    # ======================================================
    # Session Validation
    # ======================================================

    if not user:

        show_error(

            "Session Error",

            "No logged-in user.",

            window

        )

        return


    # ======================================================
    # Dashboard Permission Validation
    # ======================================================

    if not can_access_cashier_dashboard(user):

        show_error(

            "Access Denied",

            "You do not have permission to access "
            "the Cashier Dashboard.",

            window

        )

        window.destroy()

        return


    # ======================================================
    # Header
    # ======================================================

    header = tk.Label(

        window,

        text="GeoMaka POS\nCASHIER DASHBOARD",

        font=(

            "Arial",

            20,

            "bold"

        )

    )


    header.pack(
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
    # Dashboard Buttons
    # ======================================================

    button_frame = tk.Frame(
        window
    )


    button_frame.pack(
        pady=35
    )


    # ======================================================
    # Sales
    # ======================================================

    create_button(

        button_frame,

        "Sales",

        open_sales,

        can_manage_sales(user)

    )


    # ======================================================
    # Logout
    # ======================================================

    create_button(

        button_frame,

        "Logout",

        lambda:

            logout(

                window,

                on_logout

            )

    )


# ==========================================================
# Create Button
# ==========================================================

def create_button(
    parent,
    text,
    command,
    allowed=True
):
    """
    Create dashboard button.

    The button is disabled when permission
    is not granted.
    """

    button = tk.Button(

        parent,

        text=text,

        width=25,

        height=2,

        font=(

            "Arial",

            11,

            "bold"

        ),

        command=command

    )


    if not allowed:

        button.config(

            state="disabled"

        )


    button.pack(
        pady=8
    )


# ==========================================================
# Open Sales
# ==========================================================

def open_sales():
    """
    Open Sales module.

    Cashiers are allowed to access Sales.
    """

    show_info(

        "Sales",

        "Sales module will open here."

    )


# ==========================================================
# Logout
# ==========================================================

def logout(
    window,
    on_logout=None
):
    """
    Logout current cashier.
    """

    result = ask_confirmation(

        "Logout",

        "Are you sure you want to logout?",

        window

    )


    if not result:

        return


    try:

        send_logout_request()


    except Exception as error:

        print(

            "Logout request error:",

            error

        )


    clear_session()


    window.destroy()


    if on_logout:

        on_logout()
