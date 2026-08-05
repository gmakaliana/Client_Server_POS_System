"""
GeoMaka POS Settings Service

File:
    server/modules/settings/settings_service.py

Purpose:
    Provide business logic for system settings.

Responsibilities:
    - Manage business settings.
    - Manage receipt settings.
    - Manage inventory settings.
    - Manage backup settings.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)





# ==========================================================
# Get Settings
# ==========================================================

def get_settings():

    """
    Retrieve current POS settings.
    """


    result = fetch_query(

        """

        SELECT *

        FROM settings


        ORDER BY setting_id ASC


        LIMIT 1


        """

    )


    if result:

        return result[0]


    return None





# ==========================================================
# Create Default Settings
# ==========================================================

def create_default_settings():

    """
    Create default settings record
    if database is empty.
    """


    existing = get_settings()



    if existing:

        return True



    return execute_query(

        """

        INSERT INTO settings

        (

            business_name,

            receipt_header,

            receipt_footer

        )


        VALUES

        (%s,%s,%s)


        """,

        (

            "Business Name",

            "GeoMaka POS Receipt",

            "Thank You For Shopping With Us!"

        )

    )





# ==========================================================
# Update Business Information
# ==========================================================

def update_business_settings(

        business_name,

        business_address,

        business_phone,

        business_email

):

    """
    Update business information.
    """


    return execute_query(

        """

        UPDATE settings


        SET


            business_name=%s,


            business_address=%s,


            business_phone=%s,


            business_email=%s



        WHERE setting_id =

        (

            SELECT setting_id

            FROM settings

            LIMIT 1

        )



        """,

        (

            business_name,

            business_address,

            business_phone,

            business_email

        )

    )





# ==========================================================
# Update Receipt Settings
# ==========================================================

def update_receipt_settings(

        receipt_header,

        receipt_footer,

        receipt_number_start

):

    """
    Update receipt configuration.
    """


    return execute_query(

        """

        UPDATE settings



        SET


            receipt_header=%s,


            receipt_footer=%s,


            receipt_number_start=%s



        WHERE setting_id =

        (

            SELECT setting_id

            FROM settings

            LIMIT 1

        )



        """,

        (

            receipt_header,

            receipt_footer,

            receipt_number_start

        )

    )





# ==========================================================
# Update Inventory Settings
# ==========================================================

def update_inventory_settings(

        low_stock_threshold

):

    """
    Update low stock alert threshold.
    """


    return execute_query(

        """

        UPDATE settings



        SET


            low_stock_threshold=%s



        WHERE setting_id =

        (

            SELECT setting_id

            FROM settings

            LIMIT 1

        )



        """,

        (

            low_stock_threshold,

        )

    )





# ==========================================================
# Update Backup Settings
# ==========================================================

def update_backup_settings(

        automatic_backup_enabled,

        backup_location,

        backup_keep_count

):

    """
    Update automatic backup settings.
    """


    return execute_query(

        """

        UPDATE settings



        SET


            automatic_backup_enabled=%s,


            backup_location=%s,


            backup_keep_count=%s



        WHERE setting_id =

        (

            SELECT setting_id

            FROM settings

            LIMIT 1

        )



        """,

        (

            automatic_backup_enabled,

            backup_location,

            backup_keep_count

        )

    )





# ==========================================================
# Update Last Backup Time
# ==========================================================

def update_last_backup_time():

    """
    Update backup timestamp.
    """


    return execute_query(

        """

        UPDATE settings


        SET last_backup_datetime =

        CURRENT_TIMESTAMP



        WHERE setting_id =

        (

            SELECT setting_id

            FROM settings

            LIMIT 1

        )


        """

    )





# ==========================================================
# Get Low Stock Threshold
# ==========================================================

def get_low_stock_threshold():

    """
    Return configured stock threshold.
    """


    result = fetch_query(

        """

        SELECT low_stock_threshold


        FROM settings


        LIMIT 1


        """

    )


    if result:

        return result[0][
            "low_stock_threshold"
        ]


    return 5





# ==========================================================
# Get Business Name
# ==========================================================

def get_business_name():

    """
    Return business name.
    """


    result = fetch_query(

        """

        SELECT business_name


        FROM settings


        LIMIT 1


        """

    )


    if result:

        return result[0][
            "business_name"
        ]


    return "Business Name"