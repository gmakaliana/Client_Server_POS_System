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
- Handle logout process.
- Manage dashboard lifecycle.

Company:
GeoMaka Technologies
"""


import tkinter as tk

from tkinter import messagebox



# ==========================================================
# Import Session Management
# ==========================================================

from client.auth.session import (
    get_session_user,
    clear_session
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
    focus_window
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

    Args:
        parent:
            Login window.

        on_logout:
            Function called after logout.

    Returns:
        Dashboard window.
    """


    window = tk.Toplevel(
        parent
    )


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
    Create dashboard interface.
    """


    user = get_session_user()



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



    if user:


        welcome = tk.Label(

            window,

            text=(

                f"Welcome: "

                f"{user.get('first_name')} "

                f"{user.get('last_name')}"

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

                f"{user.get('role')}"

            ),

            font=(

                "Arial",

                11

            )

        )


        role.pack(

            pady=10

        )




    button_frame = tk.Frame(

        window

    )


    button_frame.pack(

        pady=30

    )



    create_button(

        button_frame,

        "Sales",

        open_sales

    )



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
    command
):
    """
    Create dashboard button.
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


    button.pack(

        pady=8

    )





# ==========================================================
# Open Sales
# ==========================================================

def open_sales():
    """
    Open sales module.

    Sales module will be connected
    during sales development phase.
    """


    messagebox.showinfo(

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


    result = messagebox.askyesno(

        "Logout",

        "Are you sure you want to logout?"

    )


    if not result:

        return



    clear_session()



    window.destroy()



    if on_logout:

        on_logout()