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
    - Open sales window later.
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
# Cashier Dashboard Window
# ==========================================================

class CashierDashboard:


    def __init__(
            self,
            parent,
            on_logout=None
    ):

        """
        Initialize cashier dashboard.

        Args:

            parent:
                Parent Tkinter window.

            on_logout:
                Function called after logout.

        """


        self.parent = parent

        self.on_logout = on_logout



        self.window = tk.Toplevel(
            parent
        )


        self.window.title(
            "GeoMaka POS - Cashier Dashboard"
        )


        self.window.geometry(
            "800x550"
        )


        self.window.resizable(
            False,
            False
        )


        self.window.protocol(
            "WM_DELETE_WINDOW",
            self.logout
        )



        self.create_interface()





# ==========================================================
# Create Interface
# ==========================================================

    def create_interface(self):


        user = get_session_user()



        # ==================================================
        # Header
        # ==================================================

        header = tk.Label(

            self.window,

            text="GeoMaka POS Cashier",

            font=(

                "Arial",

                18,

                "bold"

            )

        )


        header.pack(
            pady=20
        )





        # ==================================================
        # User Information
        # ==================================================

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



            role = tk.Label(

                self.window,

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

                pady=(0,20)

            )





        # ==================================================
        # Dashboard Buttons
        # ==================================================

        button_frame = tk.Frame(

            self.window

        )


        button_frame.pack(

            pady=20

        )





        # Sales Button

        self.create_button(

            button_frame,

            "Sales",

            self.open_sales

        )





        # Logout Button

        self.create_button(

            button_frame,

            "Logout",

            self.logout

        )







# ==========================================================
# Create Button
# ==========================================================

    def create_button(
            self,
            parent,
            text,
            command
    ):


        button = tk.Button(

            parent,

            text=text,

            width=25,

            height=2,

            command=command

        )


        button.pack(

            pady=5

        )







# ==========================================================
# Open Sales
# ==========================================================

    def open_sales(self):

        """
        Open sales module.

        Sales window will be connected
        in later development phase.
        """


        messagebox.showinfo(

            "Sales",

            "Sales Window will open here."

        )







# ==========================================================
# Logout
# ==========================================================

    def logout(self):

        """
        Logout current cashier.

        Responsibilities:

        - Clear client session.
        - Close dashboard.
        - Return to login window.
        """


        result = messagebox.askyesno(

            "Logout",

            "Are you sure you want to logout?"

        )


        if not result:

            return





        # Clear current session

        clear_session()





        # Close dashboard

        self.window.destroy()





        # Notify application

        if self.on_logout:


            self.on_logout()