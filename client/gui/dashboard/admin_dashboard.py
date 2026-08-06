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
    - Open management windows.
    - Handle logout process.

Company:
    GeoMaka Technologies
"""


import tkinter as tk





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

    focus_window,

    ask_confirmation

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





        title = tk.Label(

            self.window,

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







        button_frame = tk.Frame(

            self.window

        )


        button_frame.pack(

            pady=35

        )



        # Keep columns aligned

        for column in range(3):


            button_frame.grid_columnconfigure(

                column,

                weight=1

            )





        button_width = 18

        button_height = 2





        # ==================================================
        # ROW 1
        # ==================================================


        self.create_button(

            button_frame,

            "Sales",

            self.open_sales,

            0,

            0,

            button_width,

            button_height

        )





        self.create_button(

            button_frame,

            "Products",

            self.open_products,

            0,

            1,

            button_width,

            button_height,

            can_manage_products(user)

        )





        self.create_button(

            button_frame,

            "Suppliers",

            self.open_suppliers,

            0,

            2,

            button_width,

            button_height,

            can_manage_suppliers(user)

        )





        # ==================================================
        # ROW 2
        # ==================================================


        self.create_button(

            button_frame,

            "Users",

            self.open_users,

            1,

            0,

            button_width,

            button_height

        )





        self.create_button(

            button_frame,

            "Expenses",

            self.open_expenses,

            1,

            1,

            button_width,

            button_height,

            can_manage_expenses(user)

        )





        self.create_button(

            button_frame,

            "Reports",

            self.open_reports,

            1,

            2,

            button_width,

            button_height,

            can_manage_reports(user)

        )





        # ==================================================
        # ROW 3
        # ==================================================


        self.create_button(

            button_frame,

            "Settings",

            self.open_settings,

            2,

            0,

            button_width,

            button_height,

            can_manage_settings(user)

        )





        self.create_button(

            button_frame,

            "Audit Logs",

            self.open_audit_logs,

            2,

            1,

            button_width,

            button_height,

            can_view_audit_logs(user)

        )

                # ==================================================
        # LOGOUT BUTTON
        # ==================================================

        logout_button = tk.Button(

            self.window,

            text="LOGOUT",

            width=25,

            height=2,

            font=(

                "Arial",

                11,

                "bold"

            ),

            command=self.logout

        )


        logout_button.pack(

            pady=35

        )









# ==========================================================
# Create Button
# ==========================================================

    def create_button(

            self,

            parent,

            text,

            command,

            row,

            column,

            width,

            height,

            allowed=True

    ):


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

    def logout(self):


        result = ask_confirmation(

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

    def open_sales(self):


        show_info(

            "Sales",

            "Sales Window will open here."

        )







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







    def open_users(self):


        show_info(

            "Users",

            "User Management Window will open here."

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

            "Audit Logs",

            "Audit Logs Window will open here."

        )