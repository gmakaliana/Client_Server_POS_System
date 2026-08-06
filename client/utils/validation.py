"""
GeoMaka POS Validation Utilities

File:
    client/utils/validation.py

Purpose:
    Provide reusable input validation
    functions for GeoMaka POS Client.

Responsibilities:
    - Validate required fields.
    - Validate usernames.
    - Validate passwords.
    - Validate names.
    - Validate phone numbers.
    - Validate email addresses.
    - Validate prices.
    - Validate quantities.
    - Validate numeric values.

Company:
    GeoMaka Technologies
"""


import re


# ==========================================================
# Required Field
# ==========================================================

def is_required(value):
    """
    Check whether a value has been entered.

    Returns:
        bool
    """

    return bool(str(value).strip())





# ==========================================================
# Username Validation
# ==========================================================

def is_valid_username(username):
    """
    Username:
        - 3 to 30 characters
        - Letters
        - Numbers
        - Underscore

    Returns:
        bool
    """

    pattern = r"^[A-Za-z0-9_]{3,30}$"

    return bool(
        re.fullmatch(
            pattern,
            username.strip()
        )
    )





# ==========================================================
# Password Validation
# ==========================================================

def is_valid_password(password):
    """
    Minimum requirements:

    - 8 characters
    - Uppercase
    - Lowercase
    - Number
    - Special character

    Returns:
        bool
    """

    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"\d", password):
        return False

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\[\]]", password):
        return False

    return True





# ==========================================================
# Name Validation
# ==========================================================

def is_valid_name(name):
    """
    Validate person names.

    Returns:
        bool
    """

    pattern = r"^[A-Za-z\s'-]{2,50}$"

    return bool(
        re.fullmatch(
            pattern,
            name.strip()
        )
    )





# ==========================================================
# Phone Number Validation
# ==========================================================

def is_valid_phone(phone):
    """
    Allow:

    +26653239121

    53239121

    Returns:
        bool
    """

    pattern = r"^\+?[0-9]{8,15}$"

    return bool(
        re.fullmatch(
            pattern,
            phone.strip()
        )
    )





# ==========================================================
# Email Validation
# ==========================================================

def is_valid_email(email):
    """
    Validate email address.

    Returns:
        bool
    """

    pattern = (
        r"^[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+"
        r"\.[A-Za-z]{2,}$"
    )

    return bool(
        re.fullmatch(
            pattern,
            email.strip()
        )
    )





# ==========================================================
# Integer Validation
# ==========================================================

def is_integer(value):
    """
    Check integer.

    Returns:
        bool
    """

    try:

        int(value)

        return True

    except (ValueError, TypeError):

        return False





# ==========================================================
# Decimal Validation
# ==========================================================

def is_decimal(value):
    """
    Check decimal number.

    Returns:
        bool
    """

    try:

        float(value)

        return True

    except (ValueError, TypeError):

        return False





# ==========================================================
# Positive Number
# ==========================================================

def is_positive_number(value):
    """
    Validate positive number.

    Returns:
        bool
    """

    try:

        return float(value) >= 0

    except (ValueError, TypeError):

        return False





# ==========================================================
# Quantity Validation
# ==========================================================

def is_valid_quantity(quantity):
    """
    Validate stock quantity.

    Returns:
        bool
    """

    try:

        return int(quantity) >= 0

    except (ValueError, TypeError):

        return False





# ==========================================================
# Price Validation
# ==========================================================

def is_valid_price(price):
    """
    Validate product price.

    Returns:
        bool
    """

    try:

        return float(price) >= 0

    except (ValueError, TypeError):

        return False





# ==========================================================
# Barcode Validation
# ==========================================================

def is_valid_barcode(barcode):
    """
    Barcode:
        4 to 50 characters.

    Returns:
        bool
    """

    barcode = barcode.strip()

    return 4 <= len(barcode) <= 50





# ==========================================================
# Empty Text Validation
# ==========================================================

def is_not_empty(text):
    """
    Check for non-empty text.

    Returns:
        bool
    """

    return len(text.strip()) > 0