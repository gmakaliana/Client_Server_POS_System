"""
GeoMaka POS Add User Window

File:
client/gui/users/user_add_window.py

Purpose:
Provide GUI for creating new users
in GeoMaka POS.

Responsibilities:

- Collect user information.
- Validate input.
- Display only roles the current user
  is allowed to create.
- Send create request.
- Display result.

Company:
GeoMaka Technologies
"""

import tkinter as tk

from tkinter import ttk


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
    can_create_user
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
    create_user
)


# ==========================================================
# Open Add User Window
# ==========================================================

def open_user_add_window(parent):
    """
    Open Add User window.
    """

    window = tk.Toplevel(parent)

    window.title(
        "GeoMaka POS - Add User"
    )

    center_window(
        window,
        450,
        550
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

    create_widgets(
        window
    )

    return window


# ==========================================================
# Create Widgets
# ==========================================================

def create_widgets(window):
    """
    Create Add User form.
    """

    title = tk.Label(
        window,
        text="ADD NEW USER"
    )

    title.pack(
        pady=10
    )

    apply_title(
        title
    )


    # ======================================================
    # Get Current User
    # ======================================================

    current_user = get_session_user()


    # ======================================================
    # Check User Management Access
    # ======================================================

    if not current_user:

        show_error(
            "Session Error",
            "No logged-in user.",
            window
        )

        return


    # ======================================================
    # Determine Available Roles
    # ======================================================

    available_roles = get_available_roles(
        current_user
    )


    # ======================================================
    # No Create Permission
    # ======================================================

    if not available_roles:

        show_error(
            "Permission Denied",
            "You do not have permission to create users.",
            window
        )

        close_window(
            window
        )

        return


    # ======================================================
    # Form Frame
    # ======================================================

    form_frame = tk.Frame(
        window
    )

    form_frame.pack(
        padx=20,
        pady=10
    )


    # ======================================================
    # Fields
    # ======================================================

    fields = [

        ("Username", "username"),

        ("Password", "password"),

        ("Confirm Password", "confirm_password"),

        ("Role", "role"),

        ("First Name", "first_name"),

        ("Last Name", "last_name"),

        ("Phone", "phone"),

        ("Email", "email")

    ]


    for row, (label_text, field_name) in enumerate(fields):

        label = tk.Label(
            form_frame,
            text=label_text
        )

        label.grid(
            row=row,
            column=0,
            sticky="w",
            pady=5
        )


        # ==================================================
        # Role Selection
        # ==================================================

        if field_name == "role":

            entry = ttk.Combobox(

                form_frame,

                values=available_roles,

                state="readonly"

            )

            # Select the first available role
            if available_roles:

                entry.current(0)


        else:

            entry = tk.Entry(
                form_frame
            )


            if field_name in [

                "password",
                "confirm_password"

            ]:

                entry.configure(
                    show="*"
                )


        entry.grid(
            row=row,
            column=1,
            pady=5,
            padx=10
        )


        setattr(
            window,
            field_name,
            entry
        )


    # ======================================================
    # Buttons
    # ======================================================

    button_frame = tk.Frame(
        window
    )

    button_frame.pack(
        pady=20
    )


    save_button = tk.Button(

        button_frame,

        text="Create User",

        command=lambda:
            save_user(window)

    )

    save_button.pack(
        side="left",
        padx=5
    )


    cancel_button = tk.Button(

        button_frame,

        text="Cancel",

        command=lambda:
            close_window(window)

    )

    cancel_button.pack(
        side="left",
        padx=5
    )


# ==========================================================
# Get Available Roles
# ==========================================================

def get_available_roles(
    current_user
):
    """
    Return the roles that the current user
    is permitted to create.

    Role matrix:

        System Admin:
            Default Admin
            Admin
            Cashier

        Default Admin:
            Admin
            Cashier

        Admin:
            Cashier

        Cashier:
            None

    The client uses this for GUI visibility.

    The server performs the final permission
    validation.
    """

    roles = [

        "Default Admin",
        "Admin",
        "Cashier"

    ]


    available_roles = []


    for role in roles:

        if can_create_user(
            current_user,
            role
        ):

            available_roles.append(
                role
            )


    return available_roles


# ==========================================================
# Save User
# ==========================================================

def save_user(window):
    """
    Collect data and create user.
    """

    # ======================================================
    # Get Current User
    # ======================================================

    current_user = get_session_user()


    if not current_user:

        show_error(
            "Session Error",
            "No logged-in user.",
            window
        )

        return


    # ======================================================
    # Collect Form Data
    # ======================================================

    username = window.username.get().strip()

    password = window.password.get().strip()

    confirm_password = (
        window.confirm_password.get().strip()
    )

    role = window.role.get().strip()

    first_name = window.first_name.get().strip()

    last_name = window.last_name.get().strip()

    phone = window.phone.get().strip()

    email = window.email.get().strip()


    # ======================================================
    # Validate Username
    # ======================================================

    if not username:

        show_error(
            "Validation Error",
            "Username is required.",
            window
        )

        return


    # ======================================================
    # Validate Password
    # ======================================================

    if not password:

        show_error(
            "Validation Error",
            "Password is required.",
            window
        )

        return


    if len(password) < 8:

        show_error(
            "Validation Error",
            "Password must contain at least 8 characters.",
            window
        )

        return


    # ======================================================
    # Confirm Password
    # ======================================================

    if password != confirm_password:

        show_error(
            "Validation Error",
            "Passwords do not match.",
            window
        )

        return


    # ======================================================
    # Validate Role
    # ======================================================

    if not role:

        show_error(
            "Validation Error",
            "Role is required.",
            window
        )

        return


    # ======================================================
    # Client Permission Check
    # ======================================================

    if not can_create_user(
        current_user,
        role
    ):

        show_error(
            "Permission Denied",
            "You are not allowed to create this role.",
            window
        )

        return


    # ======================================================
    # Send Create Request
    # ======================================================

    response = create_user(

        username,

        password,

        role,

        first_name,

        last_name,

        phone,

        email

    )


    # ======================================================
    # Process Response
    # ======================================================

    if response and response.get(
        "success"
    ):

        show_info(
            "Success",
            "User created successfully.",
            window
        )

        close_window(
            window
        )

        return


    # ======================================================
    # Display Error
    # ======================================================

    message = (
        "Unable to create user."
    )


    if response:

        message = response.get(
            "message",
            message
        )


    show_error(
        "Create User Failed",
        message,
        window
    )
    