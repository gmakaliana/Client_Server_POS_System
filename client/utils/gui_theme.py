"""
GeoMaka POS GUI Theme

File:
    client/utils/gui_theme.py

Purpose:
    Provide common GUI styling
    for GeoMaka POS client windows.

Company:
    GeoMaka Technologies
"""





import tkinter as tk





# ==========================================================
# Apply Application Theme
# ==========================================================

def apply_theme(window):

    """
    Apply common theme settings
    to a Tkinter window.

    Args:
        window:
            Tkinter window object.

    Returns:
        None
    """



    try:


        window.configure(

            bg="#f5f5f5"

        )


        for widget in window.winfo_children():


            apply_widget_theme(

                widget

            )



    except Exception as error:


        print(

            "Theme error:",

            error

        )







# ==========================================================
# Apply Widget Theme
# ==========================================================

def apply_widget_theme(widget):

    """
    Apply styling to child widgets.
    """



    try:


        if isinstance(

            widget,

            tk.Label

        ):


            widget.configure(

                bg="#f5f5f5"

            )



        elif isinstance(

            widget,

            tk.Frame

        ):


            widget.configure(

                bg="#f5f5f5"

            )



    except Exception:


        pass