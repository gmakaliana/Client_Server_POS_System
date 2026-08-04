"""
GeoMaka POS Suppliers API

File:
    server/api/suppliers_api.py

Purpose:
    Handle supplier-related requests
    from GeoMaka POS clients.

Responsibilities:
    - Retrieve suppliers.
    - Search suppliers.
    - Validate supplier permissions.
    - Prepare supplier responses.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_manage_suppliers
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Get All Suppliers API
# ==========================================================

def get_suppliers_api(
        current_user
):
    """
    Retrieve all suppliers.

    Args:
        current_user(dict)

    Returns:
        dict
    """

    try:


        suppliers = fetch_query(

            """

            SELECT

                supplier_id,

                supplier_name,

                phone,

                address,

                created_at


            FROM suppliers


            ORDER BY supplier_name


            """

        )



        return success_response(

            suppliers,

            "Suppliers loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get Single Supplier API
# ==========================================================

def get_supplier_api(
        supplier_id
):
    """
    Retrieve supplier by ID.

    Args:
        supplier_id(int)

    Returns:
        dict
    """

    try:


        suppliers = fetch_query(

            """

            SELECT

                supplier_id,

                supplier_name,

                phone,

                address,

                created_at


            FROM suppliers


            WHERE supplier_id=%s


            """,

            (

                supplier_id,

            )

        )



        if not suppliers:


            return failed_response(

                "Supplier not found."

            )



        return success_response(

            suppliers[0]

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Search Supplier API
# ==========================================================

def search_suppliers_api(
        keyword
):
    """
    Search suppliers by name,
    phone, or address.
    """

    try:


        suppliers = fetch_query(

            """

            SELECT

                supplier_id,

                supplier_name,

                phone,

                address


            FROM suppliers


            WHERE

                supplier_name ILIKE %s


            OR

                phone ILIKE %s


            OR

                address ILIKE %s


            ORDER BY supplier_name


            """,

            (

                f"%{keyword}%",

                f"%{keyword}%",

                f"%{keyword}%"

            )

        )



        return success_response(

            suppliers,

            "Search completed."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Create Supplier Permission API
# ==========================================================

def create_supplier_api(
        current_user
):
    """
    Verify permission before creating supplier.

    Actual database operation will be handled by:

        server/modules/suppliers/supplier_service.py

    """



    if not can_manage_suppliers(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )





# ==========================================================
# Update Supplier Permission API
# ==========================================================

def update_supplier_api(
        current_user
):
    """
    Verify permission before updating supplier.
    """



    if not can_manage_suppliers(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )





# ==========================================================
# Delete Supplier Permission API
# ==========================================================

def delete_supplier_api(
        current_user
):
    """
    Verify permission before deleting supplier.
    """



    if not can_manage_suppliers(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )