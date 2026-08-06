"""
GeoMaka POS User Management Window

File:
client/gui/users/user_management_window.py

Purpose:
Provide User Management GUI
for GeoMaka POS Client.

Responsibilities:

- Display users list.
- Search users.
- Open user actions.
- Manage user controls.
- Communicate with user module.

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
    show_warning,
    show_error,
    show_info,
    ask_confirmation
)


from client.modules.users.user_management import (
    get_users,
    delete_user as delete_user_request,
    toggle_user_status as toggle_user_status_request
)





# ==========================================================
# Open User Management Window
# ==========================================================

def open_user_management_window(parent):

    """
    Open User Management window.
    """


    window = tk.Toplevel(parent)


    window.title(
        "GeoMaka POS - User Management"
    )


    center_window(
        window,
        1100,
        600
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


    window.users_data = []


    create_widgets(
        window
    )


    load_users(
        window
    )


    return window





# ==========================================================
# Create Widgets
# ==========================================================

def create_widgets(window):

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



    search_frame = tk.Frame(
        window
    )


    search_frame.pack(
        fill="x",
        padx=10
    )



    tk.Label(

        search_frame,

        text="Search:"

    ).pack(
        side="left"
    )



    entry = tk.Entry(
        search_frame
    )


    entry.pack(

        side="left",

        fill="x",

        expand=True,

        padx=5

    )


    window.search_entry = entry



    tk.Button(

        search_frame,

        text="Search",

        command=lambda:

            search_users(

                window,

                entry.get()

            )

    ).pack(
        side="left"
    )



    create_user_table(
        window
    )


    create_buttons(
        window
    )





# ==========================================================
# Create User Table
# ==========================================================

def create_user_table(window):

    frame = tk.Frame(
        window
    )


    frame.pack(

        fill="both",

        expand=True,

        padx=10,

        pady=10

    )



    columns = (

        "username",

        "role",

        "first_name",

        "last_name",

        "password_status",

        "account_status",

        "last_login",

        "created_date"

    )



    tree = ttk.Treeview(

        frame,

        columns=columns,

        show="headings"

    )



    headings = {

        "username":"Username",

        "role":"Role",

        "first_name":"First Name",

        "last_name":"Last Name",

        "password_status":"Password Status",

        "account_status":"Account Status",

        "last_login":"Last Login",

        "created_date":"Created Date"

    }



    for column in columns:


        tree.heading(

            column,

            text=headings[column]

        )


        tree.column(

            column,

            width=120

        )



    scrollbar = ttk.Scrollbar(

        frame,

        orient="vertical",

        command=tree.yview

    )


    tree.configure(

        yscrollcommand=scrollbar.set

    )


    tree.pack(

        side="left",

        fill="both",

        expand=True

    )


    scrollbar.pack(

        side="right",

        fill="y"

    )



    window.user_table = tree





# ==========================================================
# Buttons
# ==========================================================

def create_buttons(window):

    frame = tk.Frame(
        window
    )


    frame.pack(
        pady=10
    )



    buttons = [

        ("Add User", lambda:add_user(window)),

        ("Edit User", lambda:edit_user(window)),

        ("Reset Password", lambda:reset_password(window)),

        ("Activate/Deactivate", lambda:toggle_user_status(window)),

        ("Delete User", lambda:delete_user(window)),

        ("Close", lambda:close_window(window))

    ]



    for text, command in buttons:


        tk.Button(

            frame,

            text=text,

            command=command

        ).pack(

            side="left",

            padx=5

        )





# ==========================================================
# Load Users
# ==========================================================

def load_users(window):

    """
    Retrieve users from server.
    """


    try:


        window.user_table.delete(

            *window.user_table.get_children()

        )


        users = get_users()


        window.users_data = users



        for user in users:


            window.user_table.insert(

                "",

                "end",

                iid=str(

                    user["user_id"]

                ),

                values=(

                    user.get("username"),

                    user.get("role"),

                    user.get("first_name"),

                    user.get("last_name"),

                    user.get("password_status"),

                    user.get("account_status"),

                    user.get("last_login"),

                    user.get("created_date")

                )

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





# ==========================================================
# Search Users
# ==========================================================

def search_users(
        window,
        keyword
):

    keyword = keyword.lower()


    window.user_table.delete(

        *window.user_table.get_children()

    )


    for user in window.users_data:


        text = (

            user.get("username","")

            +

            user.get("first_name","")

            +

            user.get("last_name","")

        ).lower()



        if keyword in text:


            window.user_table.insert(

                "",

                "end",

                iid=str(

                    user["user_id"]

                ),

                values=(

                    user.get("username"),

                    user.get("role"),

                    user.get("first_name"),

                    user.get("last_name"),

                    user.get("password_status"),

                    user.get("account_status"),

                    user.get("last_login"),

                    user.get("created_date")

                )

            )





# ==========================================================
# Get Selected User
# ==========================================================

def get_selected_user(window):

    selected = window.user_table.selection()


    if not selected:


        show_warning(

            "No Selection",

            "Please select a user first.",

            window

        )


        return None



    user_id = int(

        selected[0]

    )



    for user in window.users_data:


        if user["user_id"] == user_id:


            return user



    return None





# ==========================================================
# Add User
# ==========================================================

def add_user(window):

    from client.gui.users.user_add_window import (

        open_user_add_window

    )


    child = open_user_add_window(

        window

    )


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

    user = get_selected_user(
        window
    )


    if user:


        from client.gui.users.user_edit_window import (

            open_user_edit_window

        )


        child = open_user_edit_window(

            window,

            user

        )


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

    user = get_selected_user(
        window
    )


    if user:


        from client.gui.users.reset_password_window import (

            open_reset_password_window

        )


        child = open_reset_password_window(

            window,

            user

        )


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

    user = get_selected_user(
        window
    )


    if user:


        response = toggle_user_status_request(

            user["user_id"]

        )


        if response.get("success"):


            show_info(

                "Success",

                "User status updated.",

                window

            )


            load_users(

                window

            )


        else:


            show_error(

                "Error",

                response.get(

                    "message",

                    "Failed."

                ),

                window

            )





# ==========================================================
# Delete User
# ==========================================================

def delete_user(window):

    user = get_selected_user(
        window
    )


    if user:


        if ask_confirmation(

            "Delete User",

            "Are you sure you want to delete this user?",

            window

        ):


            response = delete_user_request(

                user["user_id"]

            )



            if response.get("success"):


                show_info(

                    "Success",

                    "User deleted.",

                    window

                )


                load_users(

                    window

                )


            else:


                show_error(

                    "Error",

                    response.get(

                        "message",

                        "Delete failed."

                    ),

                    window

                )