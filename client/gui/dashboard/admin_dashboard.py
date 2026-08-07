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

    can_manage_products,

    can_manage_suppliers,

    can_manage_expenses,

    can_manage_reports,

    can_manage_settings,

    can_view_audit_logs,

    can_manage_users,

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
    """


    window = tk.Toplevel(
        parent
    )


    window.title(
        "GeoMaka POS - Admin Dashboard"
    )


    center_window(
        window,
        900,
        600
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
    Create dashboard widgets.
    """


    user = get_session_user()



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



    if not user:


        show_error(

            "Session Error",

            "No logged in user."

        )


        return



    welcome = tk.Label(

        window,

        text=(

            f"Welcome: "

            f"{user.get('first_name','')} "

            f"{user.get('last_name','')}"

        ),

        font=(

            "Arial",

            12

        )

    )


    welcome.pack()



    role = tk.Label(

        window,

        text=(

            f"Role: "

            f"{user.get('role','')}"

        ),

        font=(

            "Arial",

            11

        )

    )


    role.pack(
        pady=5
    )



    button_frame = tk.Frame(
        window
    )


    button_frame.pack(
        pady=35
    )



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


    create_button(

        button_frame,

        "Users",

        lambda:

            open_users(window),

        1,

        0,

        width,

        height,

        can_manage_users(user)

    )



    create_button(

        button_frame,

        "Expenses",

        open_expenses,

        1,

        1,

        width,

        height,

        can_manage_expenses(user)

    )



    create_button(

        button_frame,

        "Reports",

        open_reports,

        1,

        2,

        width,

        height,

        can_manage_reports(user)

    )



    # ======================================================
    # ROW 3
    # ======================================================


    create_button(

        button_frame,

        "Settings",

        open_settings,

        2,

        0,

        width,

        height,

        can_manage_settings(user)

    )



    create_button(

        button_frame,

        "Audit Logs",

        open_audit_logs,

        2,

        1,

        width,

        height,

        can_view_audit_logs(user)

    )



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
        pady=35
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
    Create dashboard button.
    """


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



    if not allowed:


        button.config(

            state="disabled"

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
    Logout current user.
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



# ==========================================================
# Module Open Functions
# ==========================================================

def open_sales():

    show_info(

        "Sales",

        "Sales module will open here."

    )



def open_products():

    show_info(

        "Products",

        "Product management will open here."

    )



def open_suppliers():

    show_info(

        "Suppliers",

        "Supplier management will open here."

    )



def open_users(parent):

    from client.gui.users.user_management_window import (

        open_user_management_window

    )


    open_user_management_window(
        parent
    )



def open_expenses():

    show_info(

        "Expenses",

        "Expense management will open here."

    )



def open_reports():

    show_info(

        "Reports",

        "Reports module will open here."

    )



def open_settings():

    show_info(

        "Settings",

        "Settings module will open here."

    )



def open_audit_logs():

    show_info(

        "Audit Logs",

        "Audit logs module will open here."

    )