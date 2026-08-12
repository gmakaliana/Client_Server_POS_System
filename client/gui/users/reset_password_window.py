"""
GeoMaka POS Reset Password Window

File:
client/gui/users/reset_password_window.py

Purpose:
Provide GUI for resetting user
passwords in GeoMaka POS.

Responsibilities:

- Display selected username.
- Collect temporary password.
- Confirm temporary password.
- Validate password input.
- Enforce client-side password-reset permission.
- Send reset password request.
- Display result.

Security:
Server performs the final permission validation.

Company:
GeoMaka Technologies
"""


import tkinter as tk


# ==========================================================
# Session
# ==========================================================

from client.auth.session import (
    get_session_user
)


# ==========================================================
# Client Permissions
# ==========================================================

from client.auth.permissions import (
    can_reset_password
)


# ==========================================================
# Theme
# ==========================================================

from client.utils.gui_theme import (
    apply_theme,
    apply_title
)


# ==========================================================
# Window Utilities
# ==========================================================

from client.utils.window_utils import (
    center_window,
    disable_resize,
    make_modal,
    close_window,
    show_error,
    show_info
)


# ==========================================================
# User Management
# ==========================================================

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

    The selected user must be visible and
    the current user must have permission
    to reset the selected user's password.
    """

    # ======================================================
    # Get Current User
    # ======================================================

    current_user = get_session_user()


    if not current_user:

        show_error(
            "Session Error",
            "No logged-in user.",
            parent
        )

        return None


    # ======================================================
    # Validate Selected User
    # ======================================================

    if not user_data:

        show_error(
            "User Error",
            "No user selected.",
            parent
        )

        return None


    # ======================================================
    # Validate User ID
    # ======================================================

    user_id = user_data.get(
        "user_id"
    )


    if user_id is None:

        show_error(
            "User Error",
            "Selected user has no valid user ID.",
            parent
        )

        return None


    # ======================================================
    # Client-Side Permission Check
    # ======================================================

    if not can_reset_password(
        current_user,
        user_data
    ):

        show_error(
            "Permission Denied",
            "You are not allowed to reset this user's password.",
            parent
        )

        return None


    # ======================================================
    # Create Window
    # ======================================================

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


    # ======================================================
    # Store User Data
    # ======================================================

    window.user_data = user_data

    window.current_user = current_user


    # ======================================================
    # Create Interface
    # ======================================================

    create_widgets(
        window
    )


    return window


# ==========================================================
# Create Widgets
# ==========================================================

def create_widgets(
    window
):
    """
    Create reset password form.
    """

    # ======================================================
    # Title
    # ======================================================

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


    # ======================================================
    # Username
    # ======================================================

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


    # ======================================================
    # New Temporary Password
    # ======================================================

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


    # ======================================================
    # Confirm Password
    # ======================================================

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


    # ======================================================
    # Buttons
    # ======================================================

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

def save_password(
    window
):
    """
    Validate and reset the selected user's password.

    Client-side permission checks are performed
    before sending the request.

    The server remains the final security authority.
    """

    # ======================================================
    # Get Current User
    # ======================================================

    current_user = window.current_user


    # ======================================================
    # Get Target User
    # ======================================================

    target_user = window.user_data


    # ======================================================
    # Re-check Permission
    #
    # This protects against the session or selected
    # user changing while the window is open.
    # ======================================================

    if not can_reset_password(

        current_user,

        target_user

    ):

        show_error(

            "Permission Denied",

            "You are not allowed to reset this user's password.",

            window

        )

        return


    # ======================================================
    # Get Password
    # ======================================================

    new_password = (

        window.new_password.get()

        .strip()

    )


    confirm_password = (

        window.confirm_password.get()

        .strip()

    )


    # ======================================================
    # Validate Password
    # ======================================================

    if not new_password:

        show_error(

            "Validation Error",

            "Password is required.",

            window

        )

        return


    # ======================================================
    # Minimum Password Length
    # ======================================================

    if len(new_password) < 6:

        show_error(

            "Validation Error",

            "Password must contain at least 6 characters.",

            window

        )

        return


    # ======================================================
    # Confirm Password
    # ======================================================

    if not confirm_password:

        show_error(

            "Validation Error",

            "Please confirm the password.",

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


    # ======================================================
    # Get User ID
    # ======================================================

    user_id = target_user.get(
        "user_id"
    )


    if user_id is None:

        show_error(

            "Error",

            "Invalid user selected.",

            window

        )

        return


    # ======================================================
    # Send Reset Request
    # ======================================================

    response = reset_password(

        user_id,

        new_password

    )


    # ======================================================
    # Process Response
    # ======================================================

    if response and response.get(
        "success"
    ):

        show_info(

            "Success",

            "Password reset successfully.",

            window

        )


        # ==================================================
        # Clear Password Fields
        # ==================================================

        window.new_password.delete(
            0,
            tk.END
        )


        window.confirm_password.delete(
            0,
            tk.END
        )


        # ==================================================
        # Close Window
        # ==================================================

        close_window(
            window
        )

        return


    # ======================================================
    # Display Error
    # ======================================================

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