"""
GeoMaka POS Products API

File:
    server/api/products_api.py

Purpose:
    Handle product-related requests
    from GeoMaka POS clients.

Responsibilities:
    - Retrieve products.
    - Search products.
    - Check product permissions.
    - Prepare product responses.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_manage_products
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Get All Products API
# ==========================================================

def get_products_api(
        current_user
):
    """
    Retrieve all products.

    Args:
        current_user(dict)

    Returns:
        dict
    """


    try:


        products = fetch_query(

            """

            SELECT

                p.product_id,

                p.product_name,

                p.barcode,

                p.cost_price,

                p.selling_price,

                p.quantity_in_stock,

                p.supplier_id,

                s.supplier_name,

                p.created_at


            FROM products p


            LEFT JOIN suppliers s

            ON p.supplier_id = s.supplier_id


            ORDER BY p.product_id


            """

        )



        return success_response(

            products,

            "Products loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get Single Product API
# ==========================================================

def get_product_api(
        product_id
):
    """
    Retrieve product by ID.
    """


    try:


        products = fetch_query(

            """

            SELECT

                product_id,

                product_name,

                barcode,

                cost_price,

                selling_price,

                quantity_in_stock,

                supplier_id,

                created_at


            FROM products


            WHERE product_id=%s


            """,

            (

                product_id,

            )

        )



        if not products:


            return failed_response(

                "Product not found."

            )



        return success_response(

            products[0]

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Search Product API
# ==========================================================

def search_products_api(
        keyword
):
    """
    Search products by:

        - Product name
        - Barcode

    """


    try:


        products = fetch_query(

            """

            SELECT

                product_id,

                product_name,

                barcode,

                selling_price,

                quantity_in_stock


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
# Create Product Permission API
# ==========================================================

def create_product_api(
        current_user
):
    """
    Verify permission before creating product.

    Actual insertion handled by:

        server/modules/products/product_service.py

    """


    if not can_manage_products(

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
# Update Product Permission API
# ==========================================================

def update_product_api(
        current_user
):
    """
    Verify permission before updating product.
    """


    if not can_manage_products(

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
# Delete Product Permission API
# ==========================================================

def delete_product_api(
        current_user
):
    """
    Verify permission before deleting product.
    """


    if not can_manage_products(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )