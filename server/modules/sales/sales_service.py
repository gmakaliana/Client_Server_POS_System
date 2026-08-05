"""
GeoMaka POS Sales Service

File:
    server/modules/sales/sales_service.py

Purpose:
    Provide business logic for sales processing.

Responsibilities:
    - Create sales.
    - Retrieve sales.
    - Retrieve sale items.
    - Calculate totals.
    - Reduce stock after sales.
    - Generate sales history.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)





# ==========================================================
# Create Sale
# ==========================================================

def create_sale(

        user_id,

        total_amount,

        discount,

        final_amount,

        items

):
    """
    Create a complete sale.

    items format:

    [
        {
            "product_id": 1,
            "quantity": 2,
            "price": 20
        }
    ]

    """


    try:


        # ------------------------------------------
        # Create Sale Header
        # ------------------------------------------

        execute_query(

            """

            INSERT INTO sales

            (

                user_id,

                total_amount,

                discount,

                final_amount

            )


            VALUES

            (%s,%s,%s,%s)


            """,

            (

                user_id,

                total_amount,

                discount,

                final_amount

            )

        )



        # Get latest sale ID

        sale = fetch_query(

            """

            SELECT sale_id

            FROM sales

            WHERE user_id=%s


            ORDER BY sale_datetime DESC


            LIMIT 1


            """,

            (

                user_id,

            )

        )



        if not sale:


            return False, "Sale creation failed."



        sale_id = sale[0]["sale_id"]





        # ------------------------------------------
        # Insert Sale Items
        # ------------------------------------------

        for item in items:


            execute_query(

                """

                INSERT INTO sale_items

                (

                    sale_id,

                    product_id,

                    quantity,

                    price,

                    discount

                )


                VALUES

                (%s,%s,%s,%s,%s)


                """,

                (

                    sale_id,

                    item["product_id"],

                    item["quantity"],

                    item["price"],

                    item.get(
                        "discount",
                        0
                    )

                )

            )



            # --------------------------------------
            # Reduce Stock
            # --------------------------------------

            execute_query(

                """

                UPDATE products


                SET quantity_in_stock =

                quantity_in_stock - %s


                WHERE product_id=%s


                """,

                (

                    item["quantity"],

                    item["product_id"]

                )

            )



        return True, sale_id



    except Exception as error:


        return False, str(error)





# ==========================================================
# Get All Sales
# ==========================================================

def get_all_sales():

    """
    Retrieve sales history.
    """


    return fetch_query(

        """

        SELECT

            sales.sale_id,

            sales.total_amount,

            sales.discount,

            sales.final_amount,

            sales.sale_datetime,


            users.username


        FROM sales


        INNER JOIN users

        ON sales.user_id = users.user_id


        ORDER BY sales.sale_datetime DESC


        """

    )





# ==========================================================
# Get Sale By ID
# ==========================================================

def get_sale_by_id(
        sale_id
):

    """
    Retrieve single sale.
    """


    sales = fetch_query(

        """

        SELECT

            sale_id,

            user_id,

            total_amount,

            discount,

            final_amount,

            sale_datetime


        FROM sales


        WHERE sale_id=%s


        """,

        (

            sale_id,

        )

    )


    if sales:


        return sales[0]


    return None





# ==========================================================
# Get Sale Items
# ==========================================================

def get_sale_items(
        sale_id
):

    """
    Retrieve products sold
    in a specific sale.
    """


    return fetch_query(

        """

        SELECT

            sale_items.item_id,

            sale_items.product_id,

            products.product_name,

            sale_items.quantity,

            sale_items.price,

            sale_items.discount


        FROM sale_items


        INNER JOIN products


        ON sale_items.product_id =
           products.product_id


        WHERE sale_items.sale_id=%s


        """,

        (

            sale_id,

        )

    )





# ==========================================================
# Search Sales
# ==========================================================

def search_sales(
        keyword
):

    """
    Search sales.
    """


    return fetch_query(

        """

        SELECT

            sales.sale_id,

            users.username,

            sales.final_amount,

            sales.sale_datetime


        FROM sales


        INNER JOIN users


        ON sales.user_id =
           users.user_id


        WHERE

            users.username ILIKE %s


        ORDER BY sales.sale_datetime DESC


        """,

        (

            f"%{keyword}%",

        )

    )





# ==========================================================
# Get Daily Sales
# ==========================================================

def get_daily_sales():

    """
    Retrieve today's sales.
    """


    return fetch_query(

        """

        SELECT

            COUNT(*) AS total_sales,

            SUM(final_amount) AS total_amount


        FROM sales


        WHERE DATE(sale_datetime)

        = CURRENT_DATE


        """

    )