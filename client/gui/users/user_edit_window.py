"""
GeoMaka POS Edit User Window

File:
client/gui/users/user_edit_window.py

Purpose:
Provide GUI for editing existing
users in GeoMaka POS.

Responsibilities:

- Display selected user information.
- Update editable user fields.
- Enforce client-side RBAC visibility.
- Protect restricted users and fields.
- Restrict available role changes.
- Update account status.
- Send update request.

Security:
Server performs the final permission validation.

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
    can_edit_user,
    can_change_role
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
    update_user
)


# ==========================================================
# Open Edit User Window
# ==========================================================

def open_user_edit_window(
    parent,
    user_data
):
    """
    Open Edit User window.

    The target user must be editable by the
    currently authenticated user.

    Client-side RBAC controls the GUI.

    The server remains the final security
    authority.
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
    # Validate Target User
    # ======================================================

    if not user_data:

        show_error(
            "User Error",
            "No user selected.",
            parent
        )

        return None


    # ======================================================
    # Validate Target User ID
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

    if not can_edit_user(
        current_user,
        user_data
    ):

        show_error(
            "Permission Denied",
            "You are not allowed to edit this user.",
            parent
        )

        return None


    # ======================================================
    # Create Window
    # ======================================================

    window = tk.Toplevel(
        parent
    )


    window.title(
        "GeoMaka POS - Edit User"
    )


    center_window(
        window,
        450,
        500
    )


    # ======================================================
    # Disable Resize
    #
    # The operating-system minimize button
    # remains available.
    # ======================================================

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


    # ======================================================
    # Load Existing User Data
    # ======================================================

    load_user_data(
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
    Create edit user form widgets.
    """

    # ======================================================
    # Title
    # ======================================================

    title = tk.Label(
        window,
        text="EDIT USER"
    )


    title.pack(
        pady=10
    )


    apply_title(
        title
    )


    # ======================================================
    # Form
    # ======================================================

    form_frame = tk.Frame(
        window
    )


    form_frame.pack(
        padx=20,
        pady=10
    )


    # ======================================================
    # Form Fields
    # ======================================================

    fields = [

        (
            "Username",
            "username"
        ),

        (
            "Role",
            "role"
        ),

        (
            "First Name",
            "first_name"
        ),

        (
            "Last Name",
            "last_name"
        ),

        (
            "Phone",
            "phone"
        ),

        (
            "Email",
            "email"
        ),

        (
            "Account Status",
            "account_status"
        )

    ]


    # ======================================================
    # Create Fields
    # ======================================================

    for row, (
        label_text,
        field_name
    ) in enumerate(fields):

        # ==================================================
        # Field Label
        # ==================================================

        tk.Label(
            form_frame,
            text=label_text
        ).grid(
            row=row,
            column=0,
            sticky="w",
            pady=5
        )


        # ==================================================
        # Role
        # ==================================================

        if field_name == "role":

            available_roles = get_available_roles(

                window.current_user,

                window.user_data

            )


            widget = ttk.Combobox(

                form_frame,

                values=available_roles,

                state="readonly"

            )


        # ==================================================
        # Account Status
        # ==================================================

        elif field_name == "account_status":

            widget = ttk.Combobox(

                form_frame,

                values=[
                    "Active",
                    "Inactive"
                ],

                state="readonly"

            )


        # ==================================================
        # Normal Entry
        # ==================================================

        else:

            widget = tk.Entry(
                form_frame
            )


        # ==================================================
        # Place Widget
        # ==================================================

        widget.grid(
            row=row,
            column=1,
            padx=10,
            pady=5
        )


        # ==================================================
        # Store Widget Reference
        # ==================================================

        setattr(
            window,
            field_name,
            widget
        )


    # ======================================================
    # Username Cannot Be Changed
    #
    # Username is an identity field and is therefore
    # displayed as read-only.
    # ======================================================

    window.username.configure(
        state="readonly"
    )


    # ======================================================
    # Save / Cancel Buttons
    # ======================================================

    button_frame = tk.Frame(
        window
    )


    button_frame.pack(
        pady=20
    )


    # ======================================================
    # Save Changes
    # ======================================================

    save_button = tk.Button(

        button_frame,

        text="Save Changes",

        command=lambda:
            save_changes(window)

    )


    save_button.pack(
        side="left",
        padx=5
    )


    # ======================================================
    # Cancel
    # ======================================================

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


    # ======================================================
    # Store Button References
    # ======================================================

    window.save_button = save_button

    window.cancel_button = cancel_button


# ==========================================================
# Get Available Roles
# ==========================================================

def get_available_roles(
    editor,
    target_user
):
    """
    Determine which roles the editor can assign
    to the target user.

    The target user's existing role is always
    included when the target user is editable.

    This allows the editor to modify ordinary
    profile information without being forced
    to change the user's role.

    Role hierarchy:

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
            No user-management access.

    The actual role-change permission is delegated
    to can_change_role() so that this GUI remains
    consistent with the central RBAC implementation.

    The server performs the final validation.
    """

    if not editor:

        return []


    if not target_user:

        return []


    target_role = target_user.get(
        "role"
    )


    available_roles = []


    # ======================================================
    # Always Keep Existing Role
    #
    # The current role must remain available so that
    # ordinary profile edits can be saved without
    # requiring a role change.
    # ======================================================

    if target_role:

        available_roles.append(
            target_role
        )


    # ======================================================
    # Roles Which May Potentially Be Assigned
    # ======================================================

    possible_roles = [

        "Default Admin",

        "Admin",

        "Cashier"

    ]


    # ======================================================
    # Determine Additional Allowed Roles
    # ======================================================

    for role in possible_roles:

        if role in available_roles:

            continue


        if can_change_role(

            editor,

            target_user,

            role

        ):

            available_roles.append(
                role
            )


    return available_roles


# ==========================================================
# Load User Data
# ==========================================================

def load_user_data(
    window
):
    """
    Load selected user information
    into the edit form.
    """

    user = window.user_data


    # ======================================================
    # Username
    # ======================================================

    window.username.configure(
        state="normal"
    )


    window.username.delete(
        0,
        tk.END
    )


    window.username.insert(

        0,

        user.get(
            "username",
            ""
        )

    )


    window.username.configure(
        state="readonly"
    )


    # ======================================================
    # Role
    # ======================================================

    window.role.set(

        user.get(
            "role",
            ""
        )

    )


    # ======================================================
    # First Name
    # ======================================================

    window.first_name.delete(
        0,
        tk.END
    )


    window.first_name.insert(

        0,

        user.get(
            "first_name",
            ""
        )

    )


    # ======================================================
    # Last Name
    # ======================================================

    window.last_name.delete(
        0,
        tk.END
    )


    window.last_name.insert(

        0,

        user.get(
            "last_name",
            ""
        )

    )


    # ======================================================
    # Phone
    # ======================================================

    window.phone.delete(
        0,
        tk.END
    )


    window.phone.insert(

        0,

        user.get(
            "phone",
            ""
        )

    )


    # ======================================================
    # Email
    # ======================================================

    window.email.delete(
        0,
        tk.END
    )


    window.email.insert(

        0,

        user.get(
            "email",
            ""
        )

    )


    # ======================================================
    # Account Status
    # ======================================================

    account_status = user.get(
        "account_status"
    )


    # ======================================================
    # Backward-Compatible Status Handling
    #
    # Some user records may contain is_active
    # instead of account_status.
    # ======================================================

    if not account_status:

        if user.get(
            "is_active"
        ) is False:

            account_status = "Inactive"

        else:

            account_status = "Active"


    # ======================================================
    # Set Account Status
    # ======================================================

    window.account_status.set(
        account_status
    )


# ==========================================================
# Save Changes
# ==========================================================

def save_changes(
    window
):
    """
    Validate and send update request.

    Client-side validation improves the GUI
    experience.

    Client-side RBAC prevents unauthorized
    operations from the GUI.

    The server performs the final RBAC
    validation.
    """

    user = window.user_data

    current_user = window.current_user


    # ======================================================
    # Validate Current Session
    # ======================================================

    if not current_user:

        show_error(
            "Session Error",
            "No logged-in user.",
            window
        )

        return


    # ======================================================
    # Client-Side Edit Permission
    # ======================================================

    if not can_edit_user(

        current_user,

        user

    ):

        show_error(

            "Permission Denied",

            "You are not allowed to edit this user.",

            window

        )

        return


    # ======================================================
    # Validate User ID
    # ======================================================

    user_id = user.get(
        "user_id"
    )


    if user_id is None:

        show_error(

            "User Error",

            "Selected user has no valid user ID.",

            window

        )

        return


    # ======================================================
    # Collect Role
    # ======================================================

    role = window.role.get().strip()


    # ======================================================
    # Collect First Name
    # ======================================================

    first_name = (
        window.first_name.get().strip()
    )


    # ======================================================
    # Collect Last Name
    # ======================================================

    last_name = (
        window.last_name.get().strip()
    )


    # ======================================================
    # Collect Phone
    # ======================================================

    phone = (
        window.phone.get().strip()
    )


    # ======================================================
    # Collect Email
    # ======================================================

    email = (
        window.email.get().strip()
    )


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
    # Validate First Name
    # ======================================================

    if not first_name:

        show_error(

            "Validation Error",

            "First name is required.",

            window

        )

        return


    # ======================================================
    # Validate Last Name
    # ======================================================

    if not last_name:

        show_error(

            "Validation Error",

            "Last name is required.",

            window

        )

        return


    # ======================================================
    # Validate Role Selection
    #
    # The selected role must be one of the roles
    # presented by the GUI.
    # ======================================================

    available_roles = get_available_roles(

        current_user,

        user

    )


    if role not in available_roles:

        show_error(

            "Permission Denied",

            "You are not allowed to assign this role.",

            window

        )

        return


    # ======================================================
    # Validate Role Change
    # ======================================================

    original_role = user.get(
        "role"
    )


    if role != original_role:

        if not can_change_role(

            current_user,

            user,

            role

        ):

            show_error(

                "Permission Denied",

                "You are not allowed to change this user's role.",

                window

            )

            return


    # ======================================================
    # Account Status
    # ======================================================

    status = (
        window.account_status.get().strip()
    )


    if status not in [

        "Active",

        "Inactive"

    ]:

        show_error(

            "Validation Error",

            "A valid account status is required.",

            window

        )

        return


    # ======================================================
    # Convert Status To Boolean
    # ======================================================

    is_active = (

        status == "Active"

    )


    # ======================================================
    # Send Update Request
    #
    # The server remains responsible for:
    #
    # - Authentication
    # - Authorization
    # - Role validation
    # - User existence
    # - Account status validation
    # - Database update
    # ======================================================

    try:

        response = update_user(

            user_id,

            role,

            first_name,

            last_name,

            phone,

            email,

            is_active

        )

    except Exception as error:

        print(
            "Update user error:",
            error
        )


        show_error(

            "Update Failed",

            "Unable to update user.",

            window

        )

        return


    # ======================================================
    # Process Successful Response
    # ======================================================

    if response and response.get(
        "success"
    ):

        show_info(

            "Success",

            "User updated successfully.",

            window

        )


        close_window(
            window
        )


        return


    # ======================================================
    # Process Failed Response
    # ======================================================

    message = (
        "Unable to update user."
    )


    if response:

        message = response.get(

            "message",

            message

        )


    show_error(

        "Update Failed",

        message,

        window

    )