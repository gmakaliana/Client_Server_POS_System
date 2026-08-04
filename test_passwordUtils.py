from server.auth.password_utils import (
    hash_password,
    verify_password
)

password = "SystemAdmin@123"

hashed = hash_password(password)

print(hashed)

print(
    verify_password(
        "SystemAdmin@123",
        hashed
    )
)

print(
    verify_password(
        "WrongPassword",
        hashed
    )
)