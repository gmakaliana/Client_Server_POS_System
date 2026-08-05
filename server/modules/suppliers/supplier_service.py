"""
GeoMaka POS Supplier Service

File:
    server/modules/suppliers/supplier_service.py

Purpose:
    Provide business logic for supplier management.

Responsibilities:
    - Add suppliers.
    - Update suppliers.
    - Delete suppliers.
    - Retrieve suppliers.
    - Search suppliers.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)





# ==========================================================
# Get All Suppliers
# ==========================================================

def get_all_suppliers():

    """
    Retrieve all suppliers.
    """

    return fetch_query(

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





# ==========================================================
# Get Supplier By ID
# ==========================================================

def get_supplier_by_id(
        supplier_id
):

    """
    Retrieve one supplier.
    """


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



    if suppliers:

        return suppliers[0]


    return None





# ==========================================================
# Add Supplier
# ==========================================================

def add_supplier(

        supplier_name,

        phone,

        address

):

    """
    Add new supplier.
    """


    execute_query(

        """

        INSERT INTO suppliers

        (

            supplier_name,

            phone,

            address

        )


        VALUES

        (%s,%s,%s)


        """,

        (

            supplier_name,

            phone,

            address

        )

    )


    return True, "Supplier added successfully."





# ==========================================================
# Update Supplier
# ==========================================================

def update_supplier(

        supplier_id,

        supplier_name,

        phone,

        address

):

    """
    Update supplier information.
    """


    execute_query(

        """

        UPDATE suppliers


        SET

            supplier_name=%s,

            phone=%s,

            address=%s


        WHERE supplier_id=%s


        """,

        (

            supplier_name,

            phone,

            address,

            supplier_id

        )

    )


    return True, "Supplier updated successfully."





# ==========================================================
# Delete Supplier
# ==========================================================

def delete_supplier(
        supplier_id
):

    """
    Delete supplier.

    Note:
        PostgreSQL foreign key rules
        will prevent deletion if products
        still reference this supplier.
    """


    result = execute_query(

        """

        DELETE FROM suppliers


        WHERE supplier_id=%s


        """,

        (

            supplier_id,

        )

    )


    if result:


        return True, "Supplier deleted successfully."


    return False, "Unable to delete supplier."





# ==========================================================
# Search Suppliers
# ==========================================================

def search_suppliers(
        keyword
):

    """
    Search suppliers by name,
    phone, or address.
    """


    return fetch_query(

        """

        SELECT

            supplier_id,

            supplier_name,

            phone,

            address,

            created_at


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





# ==========================================================
# Check Supplier Usage
# ==========================================================

def supplier_has_products(
        supplier_id
):

    """
    Check if supplier has products.

    Used before deletion.
    """


    products = fetch_query(

        """

        SELECT product_id


        FROM products


        WHERE supplier_id=%s


        LIMIT 1


        """,

        (

            supplier_id,

        )

    )


    return bool(products)