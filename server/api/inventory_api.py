"""
GeoMaka POS Inventory API

File:
    server/api/inventory_api.py

Purpose:
    Handle inventory-related requests
    from GeoMaka POS clients.

Responsibilities:
    - Retrieve stock information.
    - Search inventory.
    - Retrieve low stock products.
    - Validate inventory permissions.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_manage_inventory
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Get Inventory API
# ==========================================================

def get_inventory_api(
        current_user
):
    """
    Retrieve all products with stock information.
    """

    try:


        if not can_manage_inventory(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        inventory = fetch_query(

            """

            SELECT

                p.product_id,

                p.product_name,

                p.barcode,

                p.cost_price,

                p.selling_price,

                p.quantity_in_stock,

                s.supplier_name


            FROM products p


            LEFT JOIN suppliers s


            ON p.supplier_id =
               s.supplier_id


            ORDER BY p.product_name


            """

        )



        return success_response(

            inventory,

            "Inventory loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get Product Stock API
# ==========================================================

def get_product_stock_api(
        product_id
):
    """
    Retrieve stock quantity
    for a specific product.
    """

    try:


        product = fetch_query(

            """

            SELECT

                product_id,

                product_name,

                quantity_in_stock


            FROM products


            WHERE product_id=%s


            """,

            (

                product_id,

            )

        )



        if not product:


            return failed_response(

                "Product not found."

            )



        return success_response(

            product[0]

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Search Inventory API
# ==========================================================

def search_inventory_api(
        keyword
):
    """
    Search products in inventory.
    """

    try:


        products = fetch_query(

            """

            SELECT

                product_id,

                product_name,

                barcode,

                quantity_in_stock,

                selling_price


            FROM products


            WHERE

                product_name ILIKE %s


            OR

                barcode ILIKE %s


            ORDER BY product_name


            """,

            (

                f"%{keyword}%",

                f"%{keyword}%"

            )

        )



        return success_response(

            products,

            "Search completed."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Low Stock Products API
# ==========================================================

def get_low_stock_products_api(
        current_user
):
    """
    Retrieve products below
    configured stock threshold.
    """

    try:


        if not can_manage_inventory(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        products = fetch_query(

            """

            SELECT

                product_id,

                product_name,

                barcode,

                quantity_in_stock


            FROM products


            WHERE quantity_in_stock <=

            (

                SELECT

                    low_stock_threshold


                FROM settings


                LIMIT 1

            )


            ORDER BY quantity_in_stock ASC


            """

        )



        return success_response(

            products,

            "Low stock products loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Update Stock Permission API
# ==========================================================

def update_stock_api(
        current_user
):
    """
    Validate permission before stock update.

    Actual stock operation handled by:

        server/modules/inventory/inventory_service.py
    """



    if not can_manage_inventory(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )