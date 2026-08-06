"""
GeoMaka POS GUI Theme

File:
    client/utils/gui_theme.py

Purpose:
    Provide common GUI styling
    for GeoMaka POS Client.

Responsibilities:
    - Apply common window theme.
    - Apply widget styling.
    - Provide reusable fonts.
    - Provide reusable colors.

Company:
    GeoMaka Technologies
"""


import tkinter as tk

from tkinter import ttk





# ==========================================================
# Theme Colours
# ==========================================================

BACKGROUND_COLOR = "#f5f5f5"

FRAME_COLOR = "#f5f5f5"

LABEL_COLOR = "#f5f5f5"

ENTRY_BACKGROUND = "#ffffff"

BUTTON_BACKGROUND = "#2E86C1"

BUTTON_FOREGROUND = "#ffffff"

BUTTON_ACTIVE_BACKGROUND = "#21618C"

BUTTON_ACTIVE_FOREGROUND = "#ffffff"

DISABLED_BACKGROUND = "#d5d8dc"

DISABLED_FOREGROUND = "#7b7d7d"







# ==========================================================
# Fonts
# ==========================================================

DEFAULT_FONT = (

    "Arial",

    10

)


TITLE_FONT = (

    "Arial",

    20,

    "bold"

)


SUBTITLE_FONT = (

    "Arial",

    14,

    "bold"

)


BUTTON_FONT = (

    "Arial",

    10,

    "bold"

)







# ==========================================================
# Apply Application Theme
# ==========================================================

def apply_theme(window):

    """
    Apply GeoMaka POS theme
    to a window and all child widgets.
    """


    try:


        window.configure(

            bg=BACKGROUND_COLOR

        )


        configure_ttk_style()


        apply_children_theme(

            window

        )


    except Exception as error:


        print(

            "Theme error:",

            error

        )







# ==========================================================
# Apply Theme To Children
# ==========================================================

def apply_children_theme(parent):

    """
    Apply theme recursively to
    every widget.
    """


    for widget in parent.winfo_children():


        apply_widget_theme(

            widget

        )


        if widget.winfo_children():


            apply_children_theme(

                widget

            )







# ==========================================================
# Apply Widget Theme
# ==========================================================

def apply_widget_theme(widget):

    """
    Apply style to a widget.
    """


    try:


        # ----------------------------------------------
        # Window
        # ----------------------------------------------

        if isinstance(

                widget,

                (tk.Tk, tk.Toplevel)

        ):


            widget.configure(

                bg=BACKGROUND_COLOR

            )





        # ----------------------------------------------
        # Frame
        # ----------------------------------------------

        elif isinstance(

                widget,

                (

                    tk.Frame,

                    tk.LabelFrame

                )

        ):


            widget.configure(

                bg=FRAME_COLOR

            )





        # ----------------------------------------------
        # Label
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Label

        ):


            widget.configure(

                bg=LABEL_COLOR,

                font=DEFAULT_FONT

            )





        # ----------------------------------------------
        # Button
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Button

        ):


            widget.configure(

                bg=BUTTON_BACKGROUND,

                fg=BUTTON_FOREGROUND,

                activebackground=BUTTON_ACTIVE_BACKGROUND,

                activeforeground=BUTTON_ACTIVE_FOREGROUND,

                font=BUTTON_FONT,

                relief="raised",

                cursor="hand2"

            )





        # ----------------------------------------------
        # Entry
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Entry

        ):


            widget.configure(

                bg=ENTRY_BACKGROUND,

                font=DEFAULT_FONT,

                relief="solid",

                bd=1

            )





        # ----------------------------------------------
        # Text
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Text

        ):


            widget.configure(

                bg=ENTRY_BACKGROUND,

                font=DEFAULT_FONT

            )





        # ----------------------------------------------
        # Listbox
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Listbox

        ):


            widget.configure(

                bg=ENTRY_BACKGROUND,

                font=DEFAULT_FONT

            )





        # ----------------------------------------------
        # Checkbutton
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Checkbutton

        ):


            widget.configure(

                bg=BACKGROUND_COLOR,

                font=DEFAULT_FONT

            )





        # ----------------------------------------------
        # Radiobutton
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Radiobutton

        ):


            widget.configure(

                bg=BACKGROUND_COLOR,

                font=DEFAULT_FONT

            )





        # ----------------------------------------------
        # Scrollbar
        # ----------------------------------------------

        elif isinstance(

                widget,

                tk.Scrollbar

        ):


            pass





    except Exception:


        pass







# ==========================================================
# Configure ttk Widgets
# ==========================================================

def configure_ttk_style():

    """
    Configure ttk widget styles.
    """


    style = ttk.Style()


    try:


        style.theme_use(

            "clam"

        )


    except Exception:


        pass





    style.configure(

        "Treeview",

        font=DEFAULT_FONT,

        rowheight=24

    )



    style.configure(

        "Treeview.Heading",

        font=BUTTON_FONT

    )



    style.configure(

        "TCombobox",

        font=DEFAULT_FONT

    )



    style.configure(

        "TNotebook",

        background=BACKGROUND_COLOR

    )



    style.configure(

        "TNotebook.Tab",

        font=BUTTON_FONT

    )







# ==========================================================
# Apply Title Style
# ==========================================================

def apply_title(label):

    """
    Style a title label.
    """


    label.configure(

        bg=BACKGROUND_COLOR,

        font=TITLE_FONT

    )







# ==========================================================
# Apply Subtitle Style
# ==========================================================

def apply_subtitle(label):

    """
    Style a subtitle label.
    """


    label.configure(

        bg=BACKGROUND_COLOR,

        font=SUBTITLE_FONT

    )