"""
GeoMaka POS Change Password Window

File:
    client/gui/change_password_window.py

Purpose:
    Provide password change interface
    for GeoMaka POS users.

Responsibilities:
    - Display password change form.
    - Validate passwords.
    - Send password update request through WebSocket.
    - Remove must_change_password status.

Company:
    GeoMaka Technologies
"""


import tkinter as tk





# ==========================================================
# Import Session
# ==========================================================

from client.auth.session import (
    get_session_user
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
    is_required,
    is_valid_password
)





# ==========================================================
# Change Password Window
# ==========================================================

class ChangePasswordWindow:


    def __init__(
            self,
            root,
            server_connection,
            on_success=None
    ):

        """
        Initialize password change window.
        """


        self.root = root

        self.server_connection = server_connection

        self.on_success = on_success


        self.create_window()





    # ======================================================
    # Create Window
    # ======================================================

    def create_window(self):

        """
        Build password change interface.
        """


        self.root.title(
            "Change Password"
        )


        center_window(
            self.root,
            400,
            350
        )


        disable_resize(
            self.root
        )


        apply_theme(
            self.root
        )





        title = tk.Label(

            self.root,

            text="Change Password",

            font=(

                "Arial",

                18,

                "bold"

            )

        )


        title.pack(
            pady=20
        )





        tk.Label(

            self.root,

            text="Current Password"

        ).pack()



        self.current_password_entry = tk.Entry(

            self.root,

            show="*"

        )


        self.current_password_entry.pack()





        tk.Label(

            self.root,

            text="New Password"

        ).pack(

            pady=(10, 0)

        )



        self.new_password_entry = tk.Entry(

            self.root,

            show="*"

        )


        self.new_password_entry.pack()





        tk.Label(

            self.root,

            text="Confirm New Password"

        ).pack(

            pady=(10, 0)

        )



        self.confirm_password_entry = tk.Entry(

            self.root,

            show="*"

        )


        self.confirm_password_entry.pack()





        tk.Button(

            self.root,

            text="Update Password",

            width=18,

            command=self.change_password

        ).pack(

            pady=25

        )





        self.current_password_entry.focus_set()



        self.root.bind(

            "<Return>",

            lambda event: self.change_password()

        )









    # ======================================================
    # Change Password Action
    # ======================================================

    def change_password(self):

        """
        Validate and update password.
        """


        current_password = (

            self.current_password_entry
            .get()

        )


        new_password = (

            self.new_password_entry
            .get()

        )


        confirm_password = (

            self.confirm_password_entry
            .get()

        )





        if (

            not is_required(current_password)

            or

            not is_required(new_password)

            or

            not is_required(confirm_password)

        ):


            show_warning(

                "Password",

                "Please complete all fields."

            )


            return





        if not is_valid_password(new_password):


            show_warning(

                "Password",

                "Password must contain at least 8 characters, uppercase, lowercase, number and special character."

            )


            return





        if new_password != confirm_password:


            show_error(

                "Password",

                "New passwords do not match."

            )


            return





        user = get_session_user()



        if not user:


            show_error(

                "Session Error",

                "No logged-in user found."

            )


            return





        # ==================================================
        # SEND WEBSOCKET REQUEST
        # ==================================================

        response = self.server_connection.send_request(

            {

                "action":

                    "change_password",


                "user_id":

                    user.get(
                        "user_id"
                    ),


                "current_password":

                    current_password,


                "new_password":

                    new_password

            }

        )







        if not response:


            show_error(

                "Error",

                "No response from server."

            )


            return





        if response.get("status") != "success":


            show_error(

                "Password Change Failed",

                response.get(

                    "message",

                    "Unable to change password."

                )

            )


            return





        show_info(

            "Success",

            "Password changed successfully."

        )





        # ------------------------------------------
        # Update Local Session
        # ------------------------------------------

        user["must_change_password"] = False





        # ------------------------------------------
        # Close Password Window
        # ------------------------------------------

        self.root.destroy()





        # ------------------------------------------
        # Continue Application Flow
        # ------------------------------------------

        if self.on_success:

            self.on_success()