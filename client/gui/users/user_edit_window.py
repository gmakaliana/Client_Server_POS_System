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
- Protect restricted fields.
- Send update request.

Company:
GeoMaka Technologies
"""


import tkinter as tk

from tkinter import ttk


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
    """


    window = tk.Toplevel(parent)


    window.title(
        "GeoMaka POS - Edit User"
    )


    center_window(
        window,
        450,
        500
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


    load_user_data(
        window
    )


    return window




# ==========================================================
# Create Widgets
# ==========================================================

def create_widgets(window):

    """
    Create edit form widgets.
    """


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



    form_frame = tk.Frame(
        window
    )


    form_frame.pack(
        padx=20,
        pady=10
    )



    fields = [

        ("Username", "username"),

        ("Role", "role"),

        ("First Name", "first_name"),

        ("Last Name", "last_name"),

        ("Phone", "phone"),

        ("Email", "email"),

        ("Account Status", "account_status")

    ]



    for row, (label_text, field_name) in enumerate(fields):


        tk.Label(

            form_frame,

            text=label_text

        ).grid(

            row=row,

            column=0,

            sticky="w",

            pady=5

        )



        if field_name == "role":


            widget = ttk.Combobox(

                form_frame,

                values=[

                    "System Admin",

                    "Admin",

                    "Cashier"

                ],

                state="readonly"

            )


        elif field_name == "account_status":


            widget = ttk.Combobox(

                form_frame,

                values=[

                    "Active",

                    "Inactive"

                ],

                state="readonly"

            )


        else:


            widget = tk.Entry(
                form_frame
            )



        widget.grid(

            row=row,

            column=1,

            padx=10,

            pady=5

        )



        setattr(

            window,

            field_name,

            widget

        )



    # Username cannot change

    window.username.configure(

        state="readonly"

    )



    button_frame = tk.Frame(
        window
    )


    button_frame.pack(
        pady=20
    )



    tk.Button(

        button_frame,

        text="Save Changes",

        command=lambda:

            save_changes(window)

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
# Load User Data
# ==========================================================

def load_user_data(window):

    """
    Load selected user information.
    """


    user = window.user_data



    window.username.configure(

        state="normal"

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



    window.role.set(

        user.get(

            "role",

            ""

        )

    )



    window.first_name.insert(

        0,

        user.get(

            "first_name",

            ""

        )

    )



    window.last_name.insert(

        0,

        user.get(

            "last_name",

            ""

        )

    )



    window.phone.insert(

        0,

        user.get(

            "phone",

            ""

        )

    )



    window.email.insert(

        0,

        user.get(

            "email",

            ""

        )

    )



    window.account_status.set(

        user.get(

            "account_status",

            "Active"

        )

    )





# ==========================================================
# Save Changes
# ==========================================================

def save_changes(window):

    """
    Send update request.
    """


    user = window.user_data



    response = update_user(

        user.get(
            "user_id"
        ),

        window.role.get(),

        window.first_name.get(),

        window.last_name.get(),

        window.phone.get(),

        window.email.get(),

        True

        if window.account_status.get()
        ==
        "Active"

        else False

    )



    if response.get(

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



    else:


        show_error(

            "Update Failed",

            response.get(

                "message",

                "Unable to update user."

            ),

            window

        )