"""
GeoMaka POS Login Window

File:
    client/gui/login_window.py

Purpose:
    Provide user login interface
    for GeoMaka POS Client.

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
# Import Dashboards
# ==========================================================

from client.gui.dashboard.admin_dashboard import (
    AdminDashboard
)


from client.gui.dashboard.cashier_dashboard import (
    CashierDashboard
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
    show_error
)


from client.utils.validation import (
    is_required
)







# ==========================================================
# Login Window Class
# ==========================================================

class LoginWindow:


    def __init__(
            self,
            root,
            server_connection
    ):


        self.root = root

        self.server_connection = server_connection

        self.dashboard = None

        self.password_window = None


        self.create_window()







# ======================================================
# Create Window
# ======================================================

    def create_window(self):


        self.root.title(
            "GeoMaka POS Login"
        )


        center_window(
            self.root,
            400,
            300
        )


        disable_resize(
            self.root
        )


        apply_theme(
            self.root
        )



        tk.Label(

            self.root,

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

            self.root,

            text="Username"

        ).pack()



        self.username_entry = tk.Entry(
            self.root
        )


        self.username_entry.pack()





        tk.Label(

            self.root,

            text="Password"

        ).pack(
            pady=(10,0)
        )



        self.password_entry = tk.Entry(

            self.root,

            show="*"

        )


        self.password_entry.pack()





        tk.Button(

            self.root,

            text="Login",

            width=15,

            command=self.login

        ).pack(

            pady=20

        )



        self.username_entry.focus_set()



        self.root.bind(

            "<Return>",

            lambda event: self.login()

        )







# ======================================================
# Login Action
# ======================================================

    def login(self):


        username = (

            self.username_entry
            .get()
            .strip()

        )


        password = (

            self.password_entry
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






        user = login_user(

            username,

            password,

            self.server_connection

        )






        if user is None:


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






        # ==================================================
        # FIRST LOGIN PASSWORD CHANGE
        # ==================================================

        if user.get("must_change_password"):


            self.open_change_password()

            return





        self.open_dashboard()







# ======================================================
# Open Change Password Window
# ======================================================

    def open_change_password(self):


        self.root.withdraw()



        self.password_window = tk.Toplevel(

            self.root

        )



        ChangePasswordWindow(

            self.password_window,

            self.server_connection,

            self.password_changed

        )









# ======================================================
# Password Changed Callback
# ======================================================

    def password_changed(self):


        self.open_dashboard()







# ======================================================
# Open Dashboard
# ======================================================

    def open_dashboard(self):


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



        self.root.withdraw()





        if role == "Admin":


            self.dashboard = AdminDashboard(

                self.root

            )





        elif role == "Cashier":


            self.dashboard = CashierDashboard(

                self.root,

                self.return_to_login

            )





        elif role == "System Admin":


            self.dashboard = AdminDashboard(

                self.root

            )





        else:


            show_error(

                "Login Error",

                "Unknown user role."

            )


            self.root.deiconify()







# ======================================================
# Return To Login
# ======================================================

    def return_to_login(self):


        self.root.deiconify()



        self.username_entry.delete(

            0,

            tk.END

        )


        self.password_entry.delete(

            0,

            tk.END

        )


        self.username_entry.focus_set()