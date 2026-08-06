"""
GeoMaka POS Reset Password Window

File:
client/gui/users/reset_password_window.py

Purpose:
Provide GUI for resetting user
passwords in GeoMaka POS.

Responsibilities:

- Collect temporary password.
- Validate password input.
- Send reset password request.
- Display result.

Company:
GeoMaka Technologies
"""


import tkinter as tk


from client.utils.gui_theme import (
    apply_theme,
    apply_title
)


from client.utils.window_utils import (
    center_window,
    disable_resize,
    make_modal,
    close_window,
    show_error,
    show_info
)


from client.modules.users.user_management import (
    reset_password
)




# ==========================================================
# Open Reset Password Window
# ==========================================================

def open_reset_password_window(
        parent,
        user_data
):

    """
    Open Reset Password window.
    """


    window = tk.Toplevel(parent)


    window.title(
        "GeoMaka POS - Reset Password"
    )


    center_window(
        window,
        400,
        300
    )


    disable_resize(
        window
    )


    make_modal(
        window,
        parent
    )


    apply_theme(
        window
    )


    window.user_data = user_data


    create_widgets(
        window
    )


    return window





# ==========================================================
# Create Widgets
# ==========================================================

def create_widgets(window):

    """
    Create reset password form.
    """


    title = tk.Label(

        window,

        text="RESET PASSWORD"

    )


    title.pack(

        pady=10

    )


    apply_title(
        title
    )



    tk.Label(

        window,

        text="Username"

    ).pack()



    username = tk.Entry(

        window

    )


    username.pack(

        pady=5

    )


    username.insert(

        0,

        window.user_data.get(

            "username",

            ""

        )

    )


    username.configure(

        state="readonly"

    )


    window.username = username





    tk.Label(

        window,

        text="New Temporary Password"

    ).pack()



    password = tk.Entry(

        window,

        show="*"

    )


    password.pack(

        pady=5

    )


    window.new_password = password





    tk.Label(

        window,

        text="Confirm Password"

    ).pack()



    confirm = tk.Entry(

        window,

        show="*"

    )


    confirm.pack(

        pady=5

    )


    window.confirm_password = confirm





    button_frame = tk.Frame(

        window

    )


    button_frame.pack(

        pady=15

    )



    tk.Button(

        button_frame,

        text="Reset Password",

        command=lambda:

            save_password(window)

    ).pack(

        side="left",

        padx=5

    )





    tk.Button(

        button_frame,

        text="Cancel",

        command=lambda:

            close_window(window)

    ).pack(

        side="left",

        padx=5

    )






# ==========================================================
# Save Password
# ==========================================================

def save_password(window):

    """
    Validate and reset password.
    """


    new_password = (

        window.new_password.get()

        .strip()

    )


    confirm_password = (

        window.confirm_password.get()

        .strip()

    )



    if not new_password:


        show_error(

            "Validation Error",

            "Password is required.",

            window

        )

        return




    if len(new_password) < 6:


        show_error(

            "Validation Error",

            "Password must contain at least 6 characters.",

            window

        )

        return




    if new_password != confirm_password:


        show_error(

            "Validation Error",

            "Passwords do not match.",

            window

        )

        return





    user_id = window.user_data.get(

        "user_id"

    )



    if not user_id:


        show_error(

            "Error",

            "Invalid user selected.",

            window

        )

        return





    response = reset_password(

        user_id,

        new_password

    )





    if response and response.get(

        "success"

    ):


        show_info(

            "Success",

            "Password reset successfully.",

            window

        )


        close_window(

            window

        )



    else:


        message = (

            "Unable to reset password."

        )



        if response:


            message = response.get(

                "message",

                message

            )



        show_error(

            "Reset Password Failed",

            message,

            window

        )