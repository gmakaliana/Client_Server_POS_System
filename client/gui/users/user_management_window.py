"""
GeoMaka POS User Management Window

File:
client/gui/users/user_management_window.py

Purpose:
Provide User Management GUI
for GeoMaka POS Client.

Responsibilities:

- Display users list.
- Display phone numbers and email addresses.
- Display date and time fields in YYYY-MM-DD HH:MM format.
- Open user actions.
- Manage user controls.
- Apply client-side RBAC.
- Communicate with user module.
- Allow window minimization.
- Confirm account status changes before
  activating or deactivating a user.

Security Note:
Client-side permissions control GUI visibility
and usability only.

The GeoMaka POS Server remains the final
security authority.

Company:
GeoMaka Technologies
"""

import tkinter as tk

from tkinter import ttk

from datetime import datetime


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
    close_window,
    make_modal,
    show_warning,
    show_error,
    show_info,
    ask_confirmation
)


# ==========================================================
# User Management Module
# ==========================================================

from client.modules.users.user_management import (
    get_users,
    delete_user as delete_user_request,
    toggle_user_status as toggle_user_status_request
)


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
    can_access_user_management,
    can_create_user,
    can_edit_user,
    can_reset_password,
    can_delete_user
)


# ==========================================================
# Open User Management Window
# ==========================================================

def open_user_management_window(parent):
    """
    Open User Management window.

    Only System Admin, Default Admin and Admin
    may access User Management.

    Client-side RBAC controls the GUI.

    The server remains the final security authority.
    """

    current_user = get_session_user()


    # ======================================================
    # Check Access
    # ======================================================

    if not can_access_user_management(
        current_user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to access User Management.",
            parent
        )

        return None


    # ======================================================
    # Create Window
    # ======================================================

    window = tk.Toplevel(parent)


    window.title(
        "GeoMaka POS - User Management"
    )


    center_window(
        window,
        1450,
        500
    )


    # ======================================================
    # Window Resize
    #
    # Resize is disabled.
    #
    # The operating-system minimize button
    # remains available.
    # ======================================================

    window.resizable(
        False,
        False
    )


    make_modal(
        window,
        parent
    )


    apply_theme(
        window
    )


    # ======================================================
    # Window Data
    # ======================================================

    window.users_data = []

    window.current_user = current_user


    # ======================================================
    # Create GUI
    # ======================================================

    create_widgets(
        window
    )


    # ======================================================
    # Load Users
    # ======================================================

    load_users(
        window
    )


    return window


# ==========================================================
# Create Widgets
# ==========================================================

def create_widgets(window):
    """
    Create User Management widgets.
    """

    # ======================================================
    # Title
    # ======================================================

    title = tk.Label(
        window,
        text="USER MANAGEMENT"
    )


    title.pack(
        pady=10
    )


    apply_title(
        title
    )


    # ======================================================
    # User Table
    # ======================================================

    create_user_table(
        window
    )


    # ======================================================
    # Action Buttons
    # ======================================================

    create_buttons(
        window
    )


# ==========================================================
# Format Date and Time
# ==========================================================

def format_datetime(value):
    """
    Convert a datetime value into:

        YYYY-MM-DD HH:MM

    Examples:

        2026-08-12 10:35:42
        ->
        2026-08-12 10:35

        2026-08-12T10:35:42
        ->
        2026-08-12 10:35

    Seconds are intentionally removed.

    If the value cannot be converted,
    the original value is returned.
    """

    if value is None:

        return ""


    # ======================================================
    # Already a datetime object
    # ======================================================

    if isinstance(
        value,
        datetime
    ):

        return value.strftime(
            "%Y-%m-%d %H:%M"
        )


    # ======================================================
    # Convert to string
    # ======================================================

    value = str(
        value
    ).strip()


    if not value:

        return ""


    # ======================================================
    # Try ISO datetime format
    # ======================================================

    try:

        parsed_datetime = datetime.fromisoformat(
            value
        )


        return parsed_datetime.strftime(
            "%Y-%m-%d %H:%M"
        )

    except ValueError:

        pass


    # ======================================================
    # Try Common Datetime Formats
    # ======================================================

    datetime_formats = [

        "%Y-%m-%d %H:%M:%S",

        "%Y-%m-%d %H:%M",

        "%Y-%m-%dT%H:%M:%S",

        "%Y-%m-%dT%H:%M",

        "%d-%m-%Y %H:%M:%S",

        "%d-%m-%Y %H:%M",

        "%d/%m/%Y %H:%M:%S",

        "%d/%m/%Y %H:%M"

    ]


    for date_format in datetime_formats:

        try:

            parsed_datetime = datetime.strptime(
                value,
                date_format
            )


            return parsed_datetime.strftime(
                "%Y-%m-%d %H:%M"
            )

        except ValueError:

            continue


    # ======================================================
    # Fallback
    # ======================================================

    return value


# ==========================================================
# Create User Table
# ==========================================================

def create_user_table(window):
    """
    Create users Treeview.
    """

    frame = tk.Frame(
        window
    )


    frame.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )


    # ======================================================
    # Table Columns
    # ======================================================

    columns = (

        "username",

        "role",

        "first_name",

        "last_name",

        "phone",

        "email",

        "password_status",

        "account_status",

        "last_login",

        "created_date"

    )


    tree = ttk.Treeview(
        frame,
        columns=columns,
        show="headings",
        selectmode="browse"
    )


    # ======================================================
    # Column Headings
    # ======================================================

    headings = {

        "username":
            "Username",

        "role":
            "Role",

        "first_name":
            "First Name",

        "last_name":
            "Last Name",

        "phone":
            "Phone",

        "email":
            "Email",

        "password_status":
            "Password Status",

        "account_status":
            "Account Status",

        "last_login":
            "Last Login",

        "created_date":
            "Created Date"

    }


    # ======================================================
    # Column Widths
    # ======================================================

    column_widths = {

        "username": 110,

        "role": 110,

        "first_name": 110,

        "last_name": 110,

        "phone": 110,

        "email": 200,

        "password_status": 120,

        "account_status": 110,

        "last_login": 140,

        "created_date": 140

    }


    # ======================================================
    # Configure Columns
    # ======================================================

    for column in columns:

        tree.heading(
            column,
            text=headings[column]
        )


        tree.column(
            column,
            width=column_widths.get(
                column,
                120
            ),
            anchor="center"
        )


    # ======================================================
    # Horizontal Scrollbar
    # ======================================================

    horizontal_scrollbar = ttk.Scrollbar(
        frame,
        orient="horizontal",
        command=tree.xview
    )


    tree.configure(
        xscrollcommand=horizontal_scrollbar.set
    )


    # ======================================================
    # Vertical Scrollbar
    # ======================================================

    vertical_scrollbar = ttk.Scrollbar(
        frame,
        orient="vertical",
        command=tree.yview
    )


    tree.configure(
        yscrollcommand=vertical_scrollbar.set
    )


    # ======================================================
    # Treeview
    # ======================================================

    tree.pack(
        side="left",
        fill="both",
        expand=True
    )


    vertical_scrollbar.pack(
        side="right",
        fill="y"
    )


    horizontal_scrollbar.pack(
        side="bottom",
        fill="x"
    )


    window.user_table = tree


    # ======================================================
    # Selection Event
    # ======================================================

    tree.bind(
        "<<TreeviewSelect>>",
        lambda event:
            update_action_buttons(window)
    )


# ==========================================================
# Create Buttons
# ==========================================================

def create_buttons(window):
    """
    Create User Management action buttons.
    """

    frame = tk.Frame(
        window
    )


    frame.pack(
        pady=10
    )


    # ======================================================
    # Add User
    # ======================================================

    add_button = tk.Button(
        frame,
        text="Add User",
        command=lambda:
            add_user(window)
    )


    add_button.pack(
        side="left",
        padx=5
    )


    # ======================================================
    # Edit User
    # ======================================================

    edit_button = tk.Button(
        frame,
        text="Edit User",
        command=lambda:
            edit_user(window)
    )


    edit_button.pack(
        side="left",
        padx=5
    )


    # ======================================================
    # Reset Password
    # ======================================================

    reset_button = tk.Button(
        frame,
        text="Reset Password",
        command=lambda:
            reset_password(window)
    )


    reset_button.pack(
        side="left",
        padx=5
    )


    # ======================================================
    # Toggle Account Status
    # ======================================================

    status_button = tk.Button(
        frame,
        text="Activate/Deactivate",
        command=lambda:
            toggle_user_status(window)
    )


    status_button.pack(
        side="left",
        padx=5
    )


    # ======================================================
    # Delete User
    # ======================================================

    delete_button = tk.Button(
        frame,
        text="Delete User",
        command=lambda:
            delete_user(window)
    )


    delete_button.pack(
        side="left",
        padx=5
    )


    # ======================================================
    # Close
    # ======================================================

    close_button = tk.Button(
        frame,
        text="Close",
        command=lambda:
            close_window(window)
    )


    close_button.pack(
        side="left",
        padx=5
    )


    # ======================================================
    # Store Button References
    # ======================================================

    window.add_user_button = add_button

    window.edit_user_button = edit_button

    window.reset_password_button = reset_button

    window.status_button = status_button

    window.delete_user_button = delete_button


    # ======================================================
    # Initial Button State
    # ======================================================

    update_action_buttons(
        window
    )


# ==========================================================
# Load Users
# ==========================================================

def load_users(window):
    """
    Retrieve users from the server and display them
    in the User Management table.
    """

    try:

        # ==================================================
        # Clear Existing Rows
        # ==================================================

        window.user_table.delete(
            *window.user_table.get_children()
        )


        # ==================================================
        # Retrieve Users
        # ==================================================

        users = get_users()


        if users is None:

            users = []


        window.users_data = users


        # ==================================================
        # Display Users
        # ==================================================

        for user in users:

            user_id = user.get(
                "user_id"
            )


            if user_id is None:

                continue


            # ==============================================
            # Date / Time
            # ==============================================

            last_login = format_datetime(
                user.get(
                    "last_login",
                    ""
                )
            )


            created_time = format_datetime(
                user.get(
                    "created_date",
                    ""
                )
            )


            # ==============================================
            # Account Status
            #
            # Support both account_status and is_active.
            # ==============================================

            account_status = user.get(
                "account_status"
            )


            if not account_status:

                if user.get(
                    "is_active"
                ) is False:

                    account_status = "Inactive"

                else:

                    account_status = "Active"


            # ==============================================
            # Insert Row
            # ==============================================

            window.user_table.insert(

                "",

                "end",

                iid=str(
                    user_id
                ),

                values=(

                    user.get(
                        "username",
                        ""
                    ),

                    user.get(
                        "role",
                        ""
                    ),

                    user.get(
                        "first_name",
                        ""
                    ),

                    user.get(
                        "last_name",
                        ""
                    ),

                    user.get(
                        "phone",
                        ""
                    ),

                    user.get(
                        "email",
                        ""
                    ),

                    user.get(
                        "password_status",
                        ""
                    ),

                    account_status,

                    last_login,

                    created_time

                )

            )


        # ==================================================
        # Update Button Permissions
        # ==================================================

        update_action_buttons(
            window
        )


    except Exception as error:

        print(
            "Load users error:",
            error
        )


        show_error(
            "Error",
            "Unable to load users.",
            window
        )


        # ==================================================
        # Disable Actions After Load Failure
        # ==================================================

        disable_all_action_buttons(
            window
        )


# ==========================================================
# Get Selected User
# ==========================================================

def get_selected_user(window):
    """
    Return the currently selected user.

    No selection produces a warning.
    """

    selected = window.user_table.selection()


    if not selected:

        show_warning(
            "No Selection",
            "Please select a user first.",
            window
        )

        return None


    try:

        user_id = int(
            selected[0]
        )

    except (
        ValueError,
        TypeError
    ):

        show_error(
            "Selection Error",
            "The selected user is invalid.",
            window
        )

        return None


    # ======================================================
    # Find User
    # ======================================================

    for user in window.users_data:

        try:

            if int(
                user.get(
                    "user_id"
                )
            ) == user_id:

                return user

        except (
            ValueError,
            TypeError
        ):

            continue


    show_error(
        "User Error",
        "The selected user could not be found.",
        window
    )


    return None


# ==========================================================
# Update Action Buttons
# ==========================================================

def update_action_buttons(window):
    """
    Update User Management action buttons according
    to the authenticated user's RBAC permissions.

    The following permissions are evaluated independently:

        Add User
        Edit User
        Reset Password
        Activate/Deactivate
        Delete User

    The server performs the final authorization.
    """

    current_user = get_session_user()


    # ======================================================
    # No User Management Access
    # ======================================================

    if not can_access_user_management(
        current_user
    ):

        disable_all_action_buttons(
            window
        )

        return


    # ======================================================
    # Add User
    #
    # The button is enabled only when the current
    # administrator can create at least one supported role.
    # ======================================================

    add_allowed = (

        can_create_user(
            current_user,
            "Default Admin"
        )

        or

        can_create_user(
            current_user,
            "Admin"
        )

        or

        can_create_user(
            current_user,
            "Cashier"
        )

    )


    set_button_state(
        window.add_user_button,
        add_allowed
    )


    # ======================================================
    # No Selected User
    # ======================================================

    selected = window.user_table.selection()


    if not selected:

        disable_selected_user_actions(
            window
        )

        return


    # ======================================================
    # Get Selected User ID
    # ======================================================

    try:

        user_id = int(
            selected[0]
        )

    except (
        ValueError,
        TypeError
    ):

        disable_selected_user_actions(
            window
        )

        return


    # ======================================================
    # Find Target User
    # ======================================================

    target_user = None


    for user in window.users_data:

        try:

            if int(
                user.get(
                    "user_id"
                )
            ) == user_id:

                target_user = user

                break

        except (
            ValueError,
            TypeError
        ):

            continue


    # ======================================================
    # Target User Not Found
    # ======================================================

    if not target_user:

        disable_selected_user_actions(
            window
        )

        return


    # ======================================================
    # Edit User
    # ======================================================

    edit_allowed = can_edit_user(

        current_user,

        target_user

    )


    set_button_state(
        window.edit_user_button,
        edit_allowed
    )


    # ======================================================
    # Reset Password
    # ======================================================

    reset_allowed = can_reset_password(

        current_user,

        target_user

    )


    set_button_state(
        window.reset_password_button,
        reset_allowed
    )


    # ======================================================
    # Activate / Deactivate
    #
    # Account status changes are treated as user-edit
    # operations and therefore follow can_edit_user().
    # ======================================================

    status_allowed = can_edit_user(

        current_user,

        target_user

    )


    set_button_state(
        window.status_button,
        status_allowed
    )


    # ======================================================
    # Delete User
    # ======================================================

    delete_allowed = can_delete_user(

        current_user,

        target_user

    )


    set_button_state(
        window.delete_user_button,
        delete_allowed
    )


# ==========================================================
# Disable All Action Buttons
# ==========================================================

def disable_all_action_buttons(window):
    """
    Disable every User Management action button.
    """

    set_button_state(
        window.add_user_button,
        False
    )


    set_button_state(
        window.edit_user_button,
        False
    )


    set_button_state(
        window.reset_password_button,
        False
    )


    set_button_state(
        window.status_button,
        False
    )


    set_button_state(
        window.delete_user_button,
        False
    )


# ==========================================================
# Disable Selected User Actions
# ==========================================================

def disable_selected_user_actions(window):
    """
    Disable actions that require a selected user.

    Add User remains controlled separately.
    """

    set_button_state(
        window.edit_user_button,
        False
    )


    set_button_state(
        window.reset_password_button,
        False
    )


    set_button_state(
        window.status_button,
        False
    )


    set_button_state(
        window.delete_user_button,
        False
    )


# ==========================================================
# Set Button State
# ==========================================================

def set_button_state(
    button,
    enabled
):
    """
    Enable or disable a button.
    """

    if enabled:

        button.config(
            state="normal"
        )

    else:

        button.config(
            state="disabled"
        )


# ==========================================================
# Add User
# ==========================================================

def add_user(window):
    """
    Open Add User window.

    The action is allowed only if the current user
    can create at least one supported user role.
    """

    current_user = get_session_user()


    # ======================================================
    # Check User Management Access
    # ======================================================

    if not can_access_user_management(
        current_user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to add users.",
            window
        )

        return


    # ======================================================
    # Check Actual Creation Permission
    #
    # This prevents bypassing a disabled Add User button
    # through another GUI action.
    # ======================================================

    can_add_user = (

        can_create_user(
            current_user,
            "Default Admin"
        )

        or

        can_create_user(
            current_user,
            "Admin"
        )

        or

        can_create_user(
            current_user,
            "Cashier"
        )

    )


    if not can_add_user:

        show_error(
            "Permission Denied",
            "You do not have permission to create users.",
            window
        )

        return


    # ======================================================
    # Open Add User Window
    # ======================================================

    from client.gui.users.user_add_window import (
        open_user_add_window
    )


    child = open_user_add_window(
        window
    )


    if child:

        window.wait_window(
            child
        )


        load_users(
            window
        )


# ==========================================================
# Edit User
# ==========================================================

def edit_user(window):
    """
    Open Edit User window.
    """

    user = get_selected_user(
        window
    )


    if not user:

        return


    current_user = get_session_user()


    # ======================================================
    # Permission Check
    # ======================================================

    if not can_edit_user(
        current_user,
        user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to edit this user.",
            window
        )

        return


    # ======================================================
    # Open Edit Window
    # ======================================================

    from client.gui.users.user_edit_window import (
        open_user_edit_window
    )


    child = open_user_edit_window(

        window,

        user

    )


    if child:

        window.wait_window(
            child
        )


        load_users(
            window
        )


# ==========================================================
# Reset Password
# ==========================================================

def reset_password(window):
    """
    Open Reset Password window.
    """

    user = get_selected_user(
        window
    )


    if not user:

        return


    current_user = get_session_user()


    # ======================================================
    # Permission Check
    # ======================================================

    if not can_reset_password(
        current_user,
        user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to reset this user's password.",
            window
        )

        return


    # ======================================================
    # Open Reset Password Window
    # ======================================================

    from client.gui.users.reset_password_window import (
        open_reset_password_window
    )


    child = open_reset_password_window(

        window,

        user

    )


    if child:

        window.wait_window(
            child
        )


        load_users(
            window
        )


# ==========================================================
# Toggle User Status
# ==========================================================

def toggle_user_status(window):
    """
    Activate or deactivate a user.

    A confirmation notice is displayed before
    the status is changed.
    """

    user = get_selected_user(
        window
    )


    if not user:

        return


    current_user = get_session_user()


    # ======================================================
    # Permission Check
    # ======================================================

    if not can_edit_user(
        current_user,
        user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to change this user's status.",
            window
        )

        return


    # ======================================================
    # Determine Current Status
    # ======================================================

    current_status = user.get(
        "account_status"
    )


    # ======================================================
    # Backward-Compatible Status Handling
    # ======================================================

    if not current_status:

        if user.get(
            "is_active"
        ) is False:

            current_status = "Inactive"

        else:

            current_status = "Active"


    current_status = str(
        current_status
    ).strip()


    # ======================================================
    # Determine New Status
    # ======================================================

    if current_status.lower() == "active":

        new_status = "Inactive"

    else:

        new_status = "Active"


    # ======================================================
    # Confirmation Notice
    # ======================================================

    if current_status.lower() == "active":

        notice = (

            f"User: {user.get('username', '')}\n\n"

            "This account is currently ACTIVE.\n\n"

            "Changing the account status to INACTIVE "
            "will prevent the user from logging in.\n\n"

            "Do you want to deactivate this user?"

        )

    else:

        notice = (

            f"User: {user.get('username', '')}\n\n"

            "This account is currently INACTIVE.\n\n"

            "Changing the account status to ACTIVE "
            "will allow the user to log in again.\n\n"

            "Do you want to activate this user?"

        )


    confirmed = ask_confirmation(

        "Change Account Status",

        notice,

        window

    )


    if not confirmed:

        return


    # ======================================================
    # Send Request
    # ======================================================

    response = toggle_user_status_request(

        user["user_id"]

    )


    # ======================================================
    # Process Response
    # ======================================================

    if response and response.get(
        "success"
    ):

        show_info(

            "Status Updated",

            (
                f"User '{user.get('username', '')}' "
                f"is now {new_status}."
            ),

            window

        )


        load_users(
            window
        )


        return


    # ======================================================
    # Server / Request Failure
    # ======================================================

    if response:

        message = response.get(
            "message",
            "Unable to change user account status."
        )

    else:

        message = (
            "Unable to change user account status."
        )


    show_error(

        "Status Update Failed",

        message,

        window

    )


# ==========================================================
# Delete User
# ==========================================================

def delete_user(window):
    """
    Delete a user.

    The user must pass client-side RBAC checks
    before the delete request is sent.
    """

    user = get_selected_user(
        window
    )


    if not user:

        return


    current_user = get_session_user()


    # ======================================================
    # Permission Check
    # ======================================================

    if not can_delete_user(
        current_user,
        user
    ):

        show_error(
            "Permission Denied",
            "You do not have permission to delete this user.",
            window
        )

        return


    # ======================================================
    # Confirmation
    # ======================================================

    confirmed = ask_confirmation(

        "Delete User",

        (
            f"Are you sure you want to delete user "
            f"'{user.get('username', '')}'?\n\n"

            "This action cannot be undone."
        ),

        window

    )


    if not confirmed:

        return


    # ======================================================
    # Delete Request
    # ======================================================

    response = delete_user_request(

        user["user_id"]

    )


    # ======================================================
    # Process Response
    # ======================================================

    if response and response.get(
        "success"
    ):

        show_info(
            "Success",
            "User deleted.",
            window
        )


        load_users(
            window
        )


        return


    # ======================================================
    # Display Error
    # ======================================================

    if response:

        message = response.get(
            "message",
            "Delete failed."
        )

    else:

        message = (
            "Delete failed."
        )


    show_error(

        "Delete Failed",

        message,

        window

    )
    