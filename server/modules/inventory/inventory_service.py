"""
GeoMaka POS Inventory Service

File:
    server/modules/inventory/inventory_service.py

Purpose:
    Provide business logic for inventory management.

Responsibilities:
    - Manage stock quantities.
    - Increase stock.
    - Reduce stock.
    - Monitor low stock products.
    - Provide inventory reports.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)





# ==========================================================
# Get Complete Inventory
# ==========================================================

def get_inventory():

    """
    Retrieve all products with stock information.
    """


    return fetch_query(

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



        ORDER BY product_name ASC



        """

    )





# ==========================================================
# Get Product Stock
# ==========================================================

def get_product_stock(

        product_id

):

    """
    Retrieve current stock quantity.
    """


    result = fetch_query(

        """

        SELECT


            quantity_in_stock



        FROM products



        WHERE product_id=%s



        """,

        (

            product_id,

        )

    )


    if result:


        return result[0][
            "quantity_in_stock"
        ]


    return None





# ==========================================================
# Add Stock
# ==========================================================

def add_stock(

        product_id,

        quantity

):

    """
    Increase product stock.

    Used when:
        - Receiving stock.
        - Supplier delivery.
    """


    return execute_query(

        """

        UPDATE products



        SET quantity_in_stock =

        quantity_in_stock + %s



        WHERE product_id=%s



        """,

        (

            quantity,

            product_id

        )

    )





# ==========================================================
# Remove Stock
# ==========================================================

def remove_stock(

        product_id,

        quantity

):

    """
    Reduce product stock.

    Used after successful sale.
    """


    current_stock = get_product_stock(

        product_id

    )



    if current_stock is None:


        return False





    if current_stock < quantity:


        return False





    return execute_query(

        """

        UPDATE products



        SET quantity_in_stock =

        quantity_in_stock - %s



        WHERE product_id=%s



        """,

        (

            quantity,

            product_id

        )

    )





# ==========================================================
# Set Stock Quantity
# ==========================================================

def set_stock_quantity(

        product_id,

        quantity

):

    """
    Manually set stock quantity.

    Used during:
        - Stock counting.
        - Corrections.
    """


    return execute_query(

        """

        UPDATE products



        SET quantity_in_stock=%s



        WHERE product_id=%s



        """,

        (

            quantity,

            product_id

        )

    )





# ==========================================================
# Get Low Stock Products
# ==========================================================

def get_low_stock_products(

        threshold=5

):

    """
    Retrieve products below
    stock threshold.
    """


    return fetch_query(

        """

        SELECT


            product_id,


            product_name,


            quantity_in_stock



        FROM products



        WHERE quantity_in_stock <= %s



        ORDER BY quantity_in_stock ASC



        """,

        (

            threshold,

        )

    )





# ==========================================================
# Search Inventory
# ==========================================================

def search_inventory(

        keyword

):

    """
    Search products.
    """


    return fetch_query(

        """

        SELECT


            product_id,


            product_name,


            barcode,


            quantity_in_stock,


            selling_price



        FROM products



        WHERE product_name ILIKE %s



        OR barcode ILIKE %s



        ORDER BY product_name ASC



        """,

        (

            f"%{keyword}%",


            f"%{keyword}%"

        )

    )





# ==========================================================
# Inventory Value
# ==========================================================

def get_inventory_value():

    """
    Calculate total stock value.

    Formula:

    cost_price × quantity_in_stock

    """


    result = fetch_query(

        """

        SELECT


            COALESCE(

                SUM(

                    cost_price *

                    quantity_in_stock

                ),

                0

            )

            AS inventory_value



        FROM products



        """

    )


    if result:


        return result[0][
            "inventory_value"
        ]


    return 0





# ==========================================================
# Count Products
# ==========================================================

def count_products():

    """
    Return total number
    of products.
    """


    result = fetch_query(

        """

        SELECT COUNT(*) AS total


        FROM products



        """

    )


    if result:


        return result[0]["total"]


    return 0





# ==========================================================
# Stock Availability Check
# ==========================================================

def check_stock_available(

        product_id,

        quantity

):

    """
    Check if enough stock exists
    before selling.
    """


    stock = get_product_stock(

        product_id

    )



    if stock is None:


        return False



    return stock >= quantity