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
    - Display common message boxes.
    - Close windows safely.
    - Confirm user actions.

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

    Returns:
        True if successful.
    """

    try:

        window.iconbitmap(icon_path)

        return True

    except Exception:

        return False





# ==========================================================
# Show Information Message
# ==========================================================

def show_info(
        title,
        message
):
    """
    Display information message.
    """

    messagebox.showinfo(
        title,
        message
    )





# ==========================================================
# Show Warning Message
# ==========================================================

def show_warning(
        title,
        message
):
    """
    Display warning message.
    """

    messagebox.showwarning(
        title,
        message
    )





# ==========================================================
# Show Error Message
# ==========================================================

def show_error(
        title,
        message
):
    """
    Display error message.
    """

    messagebox.showerror(
        title,
        message
    )





# ==========================================================
# Ask Yes / No Question
# ==========================================================

def ask_confirmation(
        title,
        message
):
    """
    Ask user to confirm an action.

    Returns:
        bool
    """

    return messagebox.askyesno(
        title,
        message
    )





# ==========================================================
# Close Window
# ==========================================================

def close_window(window):
    """
    Close a window.
    """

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
    Display a hidden window.
    """

    window.deiconify()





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

    window.attributes(
        "-disabled",
        True
    )





# ==========================================================
# Enable Window
# ==========================================================

def enable_window(window):
    """
    Enable user interaction.
    """

    window.attributes(
        "-disabled",
        False
    )





# ==========================================================
# Open Child Window
# ==========================================================

def open_child_window(
        parent,
        child_window_class
):
    """
    Open a child window and
    make it modal.
    """

    child = child_window_class(parent)

    child.window.transient(parent)

    child.window.grab_set()

    child.window.focus_force()

    return child





# ==========================================================
# Exit Application
# ==========================================================

def exit_application(root):
    """
    Close the application.
    """

    if ask_confirmation(
        "Exit",
        "Are you sure you want to exit GeoMaka POS?"
    ):

        root.destroy()