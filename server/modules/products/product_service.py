"""
GeoMaka POS Product Service

File:
    server/modules/products/product_service.py

Purpose:
    Provide business logic for product management.

Responsibilities:
    - Add products.
    - Update products.
    - Delete products.
    - Retrieve products.
    - Search products.
    - Update stock quantities.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)



# ==========================================================
# Get All Products
# ==========================================================

def get_all_products():

    """
    Retrieve all products.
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

        ORDER BY product_name

        """
    )



# ==========================================================
# Get Product By ID
# ==========================================================

def get_product_by_id(product_id):

    """
    Retrieve one product.
    """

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

        WHERE product_id = %s

        """,
        (
            product_id,
        )
    )

    if products:

        return products[0]

    return None



# ==========================================================
# Get Product By Barcode
# ==========================================================

def get_product_by_barcode(barcode):

    """
    Retrieve product using barcode.
    """

    products = fetch_query(
        """

        SELECT *

        FROM products

        WHERE barcode=%s

        """,
        (
            barcode,
        )
    )

    if products:

        return products[0]

    return None



# ==========================================================
# Add Product
# ==========================================================

def add_product(

        product_name,

        barcode,

        cost_price,

        selling_price,

        quantity_in_stock,

        supplier_id

):

    """
    Add new product.
    """

    existing = fetch_query(
        """

        SELECT product_id

        FROM products

        WHERE barcode=%s

        """,
        (
            barcode,
        )
    )

    if existing:

        return False, "Barcode already exists."



    execute_query(
        """

        INSERT INTO products

        (

            product_name,

            barcode,

            cost_price,

            selling_price,

            quantity_in_stock,

            supplier_id

        )

        VALUES

        (%s,%s,%s,%s,%s,%s)

        """,

        (

            product_name,

            barcode,

            cost_price,

            selling_price,

            quantity_in_stock,

            supplier_id

        )

    )

    return True, "Product added successfully."



# ==========================================================
# Update Product
# ==========================================================

def update_product(

        product_id,

        product_name,

        barcode,

        cost_price,

        selling_price,

        quantity_in_stock,

        supplier_id

):

    """
    Update product information.
    """

    execute_query(
        """

        UPDATE products

        SET

            product_name=%s,

            barcode=%s,

            cost_price=%s,

            selling_price=%s,

            quantity_in_stock=%s,

            supplier_id=%s

        WHERE product_id=%s

        """,

        (

            product_name,

            barcode,

            cost_price,

            selling_price,

            quantity_in_stock,

            supplier_id,

            product_id

        )

    )

    return True, "Product updated successfully."



# ==========================================================
# Delete Product
# ==========================================================

def delete_product(product_id):

    """
    Delete a product.
    """

    execute_query(
        """

        DELETE FROM products

        WHERE product_id=%s

        """,
        (
            product_id,
        )
    )

    return True, "Product deleted successfully."



# ==========================================================
# Search Products
# ==========================================================

def search_products(keyword):

    """
    Search products by name or barcode.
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



# ==========================================================
# Increase Stock
# ==========================================================

def increase_stock(

        product_id,

        quantity

):

    """
    Increase product stock.
    """

    execute_query(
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

    return True, "Stock increased."



# ==========================================================
# Decrease Stock
# ==========================================================

def decrease_stock(

        product_id,

        quantity

):

    """
    Reduce product stock.
    """

    execute_query(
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

    return True, "Stock updated."



# ==========================================================
# Low Stock Products
# ==========================================================

def get_low_stock_products(threshold):

    """
    Retrieve products below the
    configured stock threshold.
    """

    return fetch_query(
        """

        SELECT

            product_id,

            product_name,

            barcode,

            quantity_in_stock

        FROM products

        WHERE quantity_in_stock <= %s

        ORDER BY quantity_in_stock

        """,

        (
            threshold,
        )
    )