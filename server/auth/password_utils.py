"""
GeoMaka POS Password Utilities

File:
    server/auth/password_utils.py

Purpose:
    Provide secure password hashing and
    verification for GeoMaka POS.

Responsibilities:
    - Hash user passwords.
    - Verify user passwords.
    - Prevent plain-text password storage.

Company:
    GeoMaka Technologies
"""


import bcrypt



# ==========================================================
# Hash Password
# ==========================================================

def hash_password(password):
    """
    Hash a plain-text password using bcrypt.

    Args:
        password (str):
            Plain-text password.

    Returns:
        str:
            Secure bcrypt password hash.
    """

    password_bytes = password.encode("utf-8")

    salt = bcrypt.gensalt()

    hashed_password = bcrypt.hashpw(
        password_bytes,
        salt
    )

    return hashed_password.decode("utf-8")



# ==========================================================
# Verify Password
# ==========================================================

def verify_password(
        password,
        password_hash
):
    """
    Verify a password against a bcrypt hash.

    Args:
        password (str):
            Plain-text password.

        password_hash (str):
            Stored bcrypt password hash.

    Returns:
        bool:
            True if password is correct,
            otherwise False.
    """

    password_bytes = password.encode("utf-8")

    hash_bytes = password_hash.encode("utf-8")

    return bcrypt.checkpw(
        password_bytes,
        hash_bytes
    )



# ==========================================================
# Generate Temporary Password
# ==========================================================

def generate_temporary_password():
    """
    Generate a default temporary password.

    Returns:
        str
    """

    return "ChangeMe@123"