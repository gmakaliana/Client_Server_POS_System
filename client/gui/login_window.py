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

Company:
GeoMaka Technologies
"""


import tkinter as tk



# ==========================================================
# Import Authentication
# ==========================================================

from client.auth.login import (
    login_user
)

from client.auth.session import (
    get_session_user
)



# ==========================================================
# Import Password Change
# ==========================================================

from client.gui.change_password_window import (
    ChangePasswordWindow
)



# ==========================================================
# Import Function-Based Dashboards
# ==========================================================

from client.gui.dashboard.admin_dashboard import (
    open_admin_dashboard
)

from client.gui.dashboard.cashier_dashboard import (
    open_cashier_dashboard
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
    Create and display login window.
    """


    root.server_connection = server_connection

    root.dashboard = None

    root.password_window = None


    create_widgets(
        root
    )


    return root





# ==========================================================
# Create Window Widgets
# ==========================================================

def create_widgets(
    window
):
    """
    Create login interface.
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



    tk.Label(

        window,

        text="Username"

    ).pack()



    window.username_entry = tk.Entry(
        window
    )


    window.username_entry.pack()



    tk.Label(

        window,

        text="Password"

    ).pack(
        pady=(10,0)
    )



    window.password_entry = tk.Entry(

        window,

        show="*"

    )


    window.password_entry.pack()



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



    window.username_entry.focus_set()



    window.bind(

        "<Return>",

        lambda event:
        login(window)

    )


    window.bind(

        "<Escape>",

        lambda event:
        close_login(window)

    )





# ==========================================================
# Login Action
# ==========================================================

def login(
    window
):
    """
    Authenticate user.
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



    if (

        not is_required(username)

        or

        not is_required(password)

    ):

        show_warning(

            "Login",

            "Please enter username and password."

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

                "Server Connection",

                "Cannot connect to GeoMaka POS Server."

            )

            return



    window.login_button.config(

        state="disabled"

    )



    user = login_user(

        username,

        password,

        window.server_connection

    )



    window.login_button.config(

        state="normal"

    )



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




    if user == "inactive":


        show_error(

            "Login Failed",

            "This account is inactive."

        )


        return




    show_info(

        "Login Successful",

        f"Welcome {user['username']}"

    )



    # ======================================================
    # First Login Password Change
    # ======================================================


    if user.get(

        "must_change_password"

    ):


        open_change_password(

            window

        )


        return



    open_dashboard(

        window

    )





# ==========================================================
# Open Change Password
# ==========================================================

def open_change_password(
    window
):
    """
    Open password change window.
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



    password_window.protocol(

        "WM_DELETE_WINDOW",

        lambda:
        window.deiconify()

    )





# ==========================================================
# Password Changed
# ==========================================================

def password_changed(
    window
):
    """
    Continue after password update.
    """


    if window.password_window:

        window.password_window.destroy()



    open_dashboard(

        window

    )





# ==========================================================
# Open Dashboard
# ==========================================================

def open_dashboard(
    window
):
    """
    Open dashboard according
    to user role.
    """


    current_user = get_session_user()



    print(

        "Logged in user:",

        current_user

    )



    if not current_user:

        return



    role = current_user.get(

        "role"

    )



    allowed_roles = [

        "System Admin",

        "Admin",

        "Cashier"

    ]



    if role not in allowed_roles:


        show_error(

            "Login Error",

            "Unauthorized account role."

        )


        window.deiconify()

        return



    window.withdraw()



    if role in (

        "Admin",

        "System Admin"

    ):


        window.dashboard = open_admin_dashboard(

            window,

            lambda:
            return_to_login(window)

        )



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
    Return from dashboard
    back to login screen.
    """


    window.deiconify()



    window.username_entry.delete(

        0,

        tk.END

    )


    window.password_entry.delete(

        0,

        tk.END

    )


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