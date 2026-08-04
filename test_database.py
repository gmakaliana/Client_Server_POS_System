"""
GeoMaka POS Database Connection Test
"""


from server.database.db import (
    initialize_database_pool,
    get_database_connection,
    release_database_connection
)



print("Testing database connection...")


# Initialize pool

result = initialize_database_pool()


if result:

    print(
        "Database pool created successfully."
    )


else:

    print(
        "Database pool failed."
    )



# Get connection

connection = get_database_connection()


if connection:

    print(
        "Connected to PostgreSQL successfully."
    )


    release_database_connection(
        connection
    )


else:

    print(
        "Could not connect to database."
    )