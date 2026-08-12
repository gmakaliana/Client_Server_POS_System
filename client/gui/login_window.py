"""
GeoMaka POS Login Window

File:
client/gui/login_window.py

Purpose:
Provide user login interface
for GeoMaka POS Client.

Responsibilities:

- Authenticate users.
- Check server connection.
- Handle first login password change.
- Open role-based dashboards.
- Manage logout return.
- Allow Enter key to perform login.

Company:
GeoMaka Technologies
"""

import tkinter as tk


# ==========================================================
# Authentication
# ==========================================================

from client.auth.login import (
    login_user
)

from client.auth.session import (
    get_session_user
)


# ==========================================================
# Password Change
# ==========================================================

from client.gui.change_password_window import (
    ChangePasswordWindow
)


# ==========================================================
# Dashboards
# ==========================================================

from client.gui.dashboard.admin_dashboard import (
    open_admin_dashboard
)

from client.gui.dashboard.cashier_dashboard import (
    open_cashier_dashboard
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
    show_info,
    show_warning,
    show_error,
    ask_confirmation
)

from client.utils.validation import (
    is_required
)


# ==========================================================
# Open Login Window
# ==========================================================

def open_login_window(
    root,
    server_connection
):
    """
    Create Login window.
    """

    root.server_connection = server_connection

    root.dashboard = None

    root.password_window = None


    create_widgets(
        root
    )


    return root


# ==========================================================
# Create Widgets
# ==========================================================

def create_widgets(
    window
):
    """
    Create Login window widgets.
    """

    window.title(
        "GeoMaka POS Login"
    )


    center_window(
        window,
        400,
        300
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
            close_login(window)
    )


    # ======================================================
    # Login Title
    # ======================================================

    tk.Label(

        window,

        text="GeoMaka POS",

        font=(
            "Arial",
            20,
            "bold"
        )

    ).pack(
        pady=20
    )


    # ======================================================
    # Username
    # ======================================================

    tk.Label(
        window,
        text="Username"
    ).pack()


    window.username_entry = tk.Entry(
        window
    )


    window.username_entry.pack()


    # ======================================================
    # Password
    # ======================================================

    tk.Label(
        window,
        text="Password"
    ).pack(
        pady=(10, 0)
    )


    window.password_entry = tk.Entry(

        window,

        show="*"

    )


    window.password_entry.pack()


    # ======================================================
    # Login Button
    # ======================================================

    window.login_button = tk.Button(

        window,

        text="Login",

        width=15,

        command=lambda:
            login(window)

    )


    window.login_button.pack(
        pady=20
    )


    # ======================================================
    # ENTER KEY LOGIN
    #
    # Pressing Enter anywhere in the Login window
    # performs the same action as pressing Login.
    # ======================================================

    window.bind(
        "<Return>",
        lambda event:
            login(window)
    )


    # ======================================================
    # Initial Focus
    # ======================================================

    window.username_entry.focus_set()


# ==========================================================
# Login Action
# ==========================================================

def login(
    window
):
    """
    Authenticate the user.

    This function is used by both:

    - Login button
    - Enter key
    """

    username = (

        window.username_entry
        .get()
        .strip()

    )


    password = (

        window.password_entry
        .get()

    )


    # ======================================================
    # Validate Required Fields
    # ======================================================

    if not is_required(username) or not is_required(password):

        show_warning(

            "Login",

            "Enter username and password."

        )

        return


    # ======================================================
    # Check Server Connection
    # ======================================================

    if hasattr(

        window.server_connection,

        "is_connected"

    ):

        if not window.server_connection.is_connected():

            show_error(

                "Connection",

                "Server not connected."

            )

            return


    # ======================================================
    # Disable Login Button
    #
    # Prevent multiple login requests.
    # ======================================================

    window.login_button.config(

        state="disabled"

    )


    # ======================================================
    # Authenticate User
    # ======================================================

    user = login_user(

        username,

        password,

        window.server_connection

    )


    # ======================================================
    # Re-enable Login Button
    # ======================================================

    window.login_button.config(

        state="normal"

    )


    # ======================================================
    # Login Failed
    # ======================================================

    if user is None:

        window.password_entry.delete(

            0,

            tk.END

        )


        show_error(

            "Login Failed",

            "Invalid username or password."

        )


        return


    # ======================================================
    # Account Inactive
    # ======================================================

    if user == "inactive":

        show_error(

            "Login Failed",

            "Account inactive."

        )


        return


    # ======================================================
    # Login Successful
    # ======================================================

    show_info(

        "Login Successful",

        f"Welcome {user.get('username')}"

    )


    # ======================================================
    # First Login - Change Password
    # ======================================================

    if user.get(
        "must_change_password"
    ):

        open_change_password(

            window

        )

        return


    # ======================================================
    # Open Dashboard
    # ======================================================

    open_dashboard(

        window

    )


# ==========================================================
# Change Password
# ==========================================================

def open_change_password(
    window
):
    """
    Open Change Password window.
    """

    window.withdraw()


    password_window = tk.Toplevel(
        window
    )


    window.password_window = password_window


    ChangePasswordWindow(

        password_window,

        window.server_connection,

        lambda:
            password_changed(window)

    )


# ==========================================================
# Password Changed
# ==========================================================

def password_changed(
    window
):
    """
    Continue to dashboard after
    successful password change.
    """

    if window.password_window:

        window.password_window.destroy()


    open_dashboard(
        window
    )


# ==========================================================
# Dashboard Routing
# ==========================================================

def open_dashboard(
    window
):
    """
    Open dashboard according to
    the authenticated user's role.
    """

    current_user = get_session_user()


    # ======================================================
    # Check Session
    # ======================================================

    if not current_user:

        show_error(

            "Session Error",

            "User session missing."

        )


        window.deiconify()

        return


    # ======================================================
    # Get Role
    # ======================================================

    role = current_user.get(
        "role"
    )


    allowed_roles = [

        "System Admin",

        "Default Admin",

        "Admin",

        "Cashier"

    ]


    # ======================================================
    # Validate Role
    # ======================================================

    if role not in allowed_roles:

        show_error(

            "Access Denied",

            "Unauthorized role."

        )


        window.deiconify()

        return


    # ======================================================
    # Hide Login Window
    # ======================================================

    window.withdraw()


    # ======================================================
    # Administrative Dashboard
    # ======================================================

    if role in [

        "System Admin",

        "Default Admin",

        "Admin"

    ]:

        window.dashboard = open_admin_dashboard(

            window,

            lambda:
                return_to_login(window)

        )


    # ======================================================
    # Cashier Dashboard
    # ======================================================

    elif role == "Cashier":

        window.dashboard = open_cashier_dashboard(

            window,

            lambda:
                return_to_login(window)

        )


# ==========================================================
# Return To Login
# ==========================================================

def return_to_login(
    window
):
    """
    Return to Login window after logout.
    """

    window.deiconify()


    # ======================================================
    # Clear Username
    # ======================================================

    window.username_entry.delete(

        0,

        tk.END

    )


    # ======================================================
    # Clear Password
    # ======================================================

    window.password_entry.delete(

        0,

        tk.END

    )


    # ======================================================
    # Focus Username
    # ======================================================

    window.username_entry.focus_set()


# ==========================================================
# Close Login
# ==========================================================

def close_login(
    window
):
    """
    Close GeoMaka POS.
    """

    result = ask_confirmation(

        "Exit",

        "Exit GeoMaka POS?"

    )


    if result:

        window.destroy()
        