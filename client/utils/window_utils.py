"""
GeoMaka POS Window Utilities

File:
    client/utils/window_utils.py

Purpose:
    Provide reusable window utility
    functions for GeoMaka POS Client.

Responsibilities:
    - Center windows.
    - Disable window resizing.
    - Set application icon.
    - Display modal message boxes.
    - Confirm user actions.
    - Open modal child windows.
    - Manage window state.
    - Exit application safely.

Company:
    GeoMaka Technologies
"""


import tkinter as tk

from tkinter import messagebox





# ==========================================================
# Center Window
# ==========================================================

def center_window(
        window,
        width,
        height
):
    """
    Center a window on the screen.
    """

    window.update_idletasks()

    screen_width = window.winfo_screenwidth()

    screen_height = window.winfo_screenheight()


    x = (screen_width - width) // 2

    y = (screen_height - height) // 2


    window.geometry(
        f"{width}x{height}+{x}+{y}"
    )





# ==========================================================
# Disable Window Resize
# ==========================================================

def disable_resize(window):
    """
    Prevent window resizing.
    """

    window.resizable(
        False,
        False
    )





# ==========================================================
# Set Window Icon
# ==========================================================

def set_window_icon(
        window,
        icon_path
):
    """
    Set application icon.
    """

    try:

        window.iconbitmap(
            icon_path
        )

        return True

    except Exception:

        return False





# ==========================================================
# Make Window Modal
# ==========================================================

def make_modal(
        window,
        parent=None
):
    """
    Make a window modal.
    """

    if parent:

        window.transient(
            parent
        )

    window.grab_set()

    window.focus_force()

    window.lift()





# ==========================================================
# Remove Modal State
# ==========================================================

def release_modal(window):
    """
    Release modal window.
    """

    try:

        window.grab_release()

    except Exception:

        pass





# ==========================================================
# Show Information
# ==========================================================

def show_info(
        title,
        message,
        parent=None
):
    """
    Display information dialog.
    """

    return messagebox.showinfo(

        title,

        message,

        parent=parent

    )





# ==========================================================
# Show Warning
# ==========================================================

def show_warning(
        title,
        message,
        parent=None
):
    """
    Display warning dialog.
    """

    return messagebox.showwarning(

        title,

        message,

        parent=parent

    )





# ==========================================================
# Show Error
# ==========================================================

def show_error(
        title,
        message,
        parent=None
):
    """
    Display error dialog.
    """

    return messagebox.showerror(

        title,

        message,

        parent=parent

    )





# ==========================================================
# Ask Yes / No
# ==========================================================

def ask_confirmation(
        title,
        message,
        parent=None
):
    """
    Display confirmation dialog.
    """

    return messagebox.askyesno(

        title,

        message,

        parent=parent

    )





# ==========================================================
# Close Window
# ==========================================================

def close_window(window):
    """
    Close a window safely.
    """

    try:

        release_modal(
            window
        )

    except Exception:

        pass

    window.destroy()





# ==========================================================
# Hide Window
# ==========================================================

def hide_window(window):
    """
    Hide a window.
    """

    window.withdraw()





# ==========================================================
# Show Window
# ==========================================================

def show_window(window):
    """
    Show a hidden window.
    """

    window.deiconify()

    focus_window(
        window
    )





# ==========================================================
# Focus Window
# ==========================================================

def focus_window(window):
    """
    Bring window to front.
    """

    window.lift()

    window.focus_force()





# ==========================================================
# Disable Window
# ==========================================================

def disable_window(window):
    """
    Disable user interaction.
    """

    try:

        window.attributes(
            "-disabled",
            True
        )

    except Exception:

        pass





# ==========================================================
# Enable Window
# ==========================================================

def enable_window(window):
    """
    Enable user interaction.
    """

    try:

        window.attributes(
            "-disabled",
            False
        )

    except Exception:

        pass





# ==========================================================
# Open Child Window
# ==========================================================

def open_child_window(
        parent,
        child_window_class,
        *args,
        **kwargs
):
    """
    Open a modal child window.
    """

    child = child_window_class(

        parent,

        *args,

        **kwargs

    )


    if hasattr(

            child,

            "window"

    ):

        make_modal(

            child.window,

            parent

        )


    return child





# ==========================================================
# Exit Application
# ==========================================================

def exit_application(root):
    """
    Exit GeoMaka POS safely.
    """

    if ask_confirmation(

        "Exit",

        "Are you sure you want to exit GeoMaka POS?",

        root

    ):

        root.destroy()