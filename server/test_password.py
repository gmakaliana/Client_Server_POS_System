from server.database.db import fetch_query
from server.auth.password_utils import verify_password

user = fetch_query(
    """
    SELECT username, password_hash
    FROM users
    WHERE username = %s
    """,
    ("systemadmin",)
)

print(user)

print(
    verify_password(
        "SystemAdmin@123",
        user[0]["password_hash"]
    )
)