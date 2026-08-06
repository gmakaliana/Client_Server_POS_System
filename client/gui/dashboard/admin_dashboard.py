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
    - Check user permissions.
    - Open management windows later.
    - Handle logout process.

Company:
    GeoMaka Technologies
"""


import tkinter as tk

from tkinter import messagebox





# ==========================================================
# Import Session
# ==========================================================

from client.auth.session import (

    get_session_user,

    clear_session

)





# ==========================================================
# Import Permissions
# ==========================================================

from client.auth.permissions import (

    can_manage_products,

    can_manage_suppliers,

    can_manage_expenses,

    can_manage_reports,

    can_manage_settings,

    can_view_audit_logs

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

    focus_window

)







# ==========================================================
# Admin Dashboard Window
# ==========================================================

class AdminDashboard:


    def __init__(
            self,
            parent,
            on_logout=None
    ):


        self.parent = parent

        self.on_logout = on_logout



        self.window = tk.Toplevel(

            parent

        )



        self.window.title(

            "GeoMaka POS - Admin Dashboard"

        )



        center_window(

            self.window,

            900,

            600

        )



        disable_resize(

            self.window

        )



        apply_theme(

            self.window

        )



        self.window.protocol(

            "WM_DELETE_WINDOW",

            self.logout

        )



        self.create_interface()



        focus_window(

            self.window

        )








# ==========================================================
# Create Interface
# ==========================================================

    def create_interface(self):


        user = get_session_user()





        header = tk.Label(

            self.window,

            text="GeoMaka POS Administration",

            font=(

                "Arial",

                18,

                "bold"

            )

        )


        header.pack(

            pady=20

        )





        if user:


            welcome = tk.Label(

                self.window,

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





        frame = tk.Frame(

            self.window

        )


        frame.pack(

            pady=30

        )





        self.create_button(

            frame,

            "Products",

            self.open_products,

            can_manage_products(user)

        )





        self.create_button(

            frame,

            "Suppliers",

            self.open_suppliers,

            can_manage_suppliers(user)

        )





        self.create_button(

            frame,

            "Expenses",

            self.open_expenses,

            can_manage_expenses(user)

        )





        self.create_button(

            frame,

            "Reports",

            self.open_reports,

            can_manage_reports(user)

        )





        self.create_button(

            frame,

            "Settings",

            self.open_settings,

            can_manage_settings(user)

        )





        self.create_button(

            frame,

            "Audit Logs",

            self.open_audit_logs,

            can_view_audit_logs(user)

        )





        # ==================================================
        # Logout Button
        # ==================================================

        self.create_button(

            frame,

            "Logout",

            self.logout

        )







# ==========================================================
# Create Dashboard Button
# ==========================================================

    def create_button(
            self,
            parent,
            text,
            command,
            allowed=True
    ):


        button = tk.Button(

            parent,

            text=text,

            width=25,

            height=2,

            command=command

        )



        if not allowed:


            button.config(

                state="disabled"

            )



        button.pack(

            pady=5

        )







# ==========================================================
# Logout
# ==========================================================

    def logout(self):


        result = messagebox.askyesno(

            "Logout",

            "Are you sure you want to logout?"

        )



        if not result:


            return





        clear_session()





        self.window.destroy()





        if self.on_logout:


            self.on_logout()







# ==========================================================
# Module Open Functions
# ==========================================================

    def open_products(self):

        show_info(

            "Products",

            "Product Management Window will open here."

        )





    def open_suppliers(self):

        show_info(

            "Suppliers",

            "Supplier Management Window will open here."

        )





    def open_expenses(self):

        show_info(

            "Expenses",

            "Expense Management Window will open here."

        )





    def open_reports(self):

        show_info(

            "Reports",

            "Reports Window will open here."

        )





    def open_settings(self):

        show_info(

            "Settings",

            "Settings Window will open here."

        )





    def open_audit_logs(self):

        show_info(

            "Audit",

            "Audit Logs Window will open here."

        )