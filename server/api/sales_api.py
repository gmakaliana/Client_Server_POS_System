"""
GeoMaka POS Sales API

File:
    server/api/sales_api.py

Purpose:
    Handle sales-related requests
    from GeoMaka POS clients.

Responsibilities:
    - Retrieve sales.
    - Retrieve sale details.
    - Validate sales access.
    - Prepare sale responses.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_manage_sales
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Get All Sales API
# ==========================================================

def get_sales_api(
        current_user
):
    """
    Retrieve sales history.

    Args:
        current_user(dict)

    Returns:
        dict
    """

    try:


        if not can_manage_sales(
            current_user
        ):


            return failed_response(

                "Permission denied."

            )



        sales = fetch_query(

            """

            SELECT

                s.sale_id,

                s.user_id,

                u.username,

                s.total_amount,

                s.discount,

                s.final_amount,

                s.sale_datetime


            FROM sales s


            INNER JOIN users u

            ON s.user_id = u.user_id


            ORDER BY s.sale_datetime DESC


            """

        )



        return success_response(

            sales,

            "Sales loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get Sale By ID API
# ==========================================================

def get_sale_api(
        sale_id
):
    """
    Retrieve one sale.
    """

    try:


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



        if not sales:


            return failed_response(

                "Sale not found."

            )



        return success_response(

            sales[0]

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get Sale Items API
# ==========================================================

def get_sale_items_api(
        sale_id
):
    """
    Retrieve products sold
    in a specific sale.
    """

    try:


        items = fetch_query(

            """

            SELECT

                si.item_id,

                si.product_id,

                p.product_name,

                si.quantity,

                si.price,

                si.discount


            FROM sale_items si


            INNER JOIN products p


            ON si.product_id = p.product_id


            WHERE si.sale_id=%s


            """,

            (

                sale_id,

            )

        )



        return success_response(

            items,

            "Sale items loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Create Sale Permission API
# ==========================================================

def create_sale_api(
        current_user
):
    """
    Validate permission before sale creation.

    Actual transaction handled by:

        server/modules/sales/sales_service.py

    """



    if not can_manage_sales(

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
# Cancel Sale Permission API
# ==========================================================

def cancel_sale_api(
        current_user
):
    """
    Validate permission before
    cancelling a sale.
    """



    if not can_manage_sales(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )