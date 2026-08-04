from server.database.create_tables import create_tables


print(
    "Creating GeoMaka POS database tables..."
)


result = create_tables()


if result:

    print(
        "Tables created successfully."
    )

else:

    print(
        "Table creation failed."
    )