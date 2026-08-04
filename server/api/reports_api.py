"""
GeoMaka POS Reports API

File:
    server/api/reports_api.py

Purpose:
    Handle reporting requests
    from GeoMaka POS clients.

Responsibilities:
    - Retrieve sales reports.
    - Retrieve expense reports.
    - Retrieve inventory reports.
    - Validate report permissions.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_manage_reports
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Sales Summary Report API
# ==========================================================

def sales_summary_report_api(
        current_user
):
    """
    Generate sales summary.
    """

    try:


        if not can_manage_reports(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )



        report = fetch_query(

            """

            SELECT

                COUNT(sale_id)
                AS total_sales,


                COALESCE(
                    SUM(final_amount),
                    0
                )
                AS total_revenue


            FROM sales


            """

        )



        return success_response(

            report[0],

            "Sales report generated."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Daily Sales Report API
# ==========================================================

def daily_sales_report_api(
        current_user
):
    """
    Retrieve today's sales.
    """

    try:


        if not can_manage_reports(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )



        report = fetch_query(

            """

            SELECT

                sale_id,

                final_amount,

                sale_datetime


            FROM sales


            WHERE DATE(sale_datetime)
            =
            CURRENT_DATE


            ORDER BY sale_datetime DESC


            """

        )



        return success_response(

            report,

            "Daily sales loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Expense Report API
# ==========================================================

def expense_report_api(
        current_user
):
    """
    Retrieve expense summary.
    """

    try:


        if not can_manage_reports(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )



        report = fetch_query(

            """

            SELECT

                ec.category_name,


                SUM(e.amount)
                AS total_amount


            FROM expenses e


            INNER JOIN expense_categories ec


            ON e.category_id =
               ec.category_id



            GROUP BY ec.category_name


            ORDER BY total_amount DESC


            """

        )



        return success_response(

            report,

            "Expense report generated."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Inventory Report API
# ==========================================================

def inventory_report_api(
        current_user
):
    """
    Generate inventory report.
    """

    try:


        if not can_manage_reports(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )



        report = fetch_query(

            """

            SELECT

                product_id,

                product_name,

                quantity_in_stock,

                selling_price


            FROM products


            ORDER BY product_name


            """

        )



        return success_response(

            report,

            "Inventory report generated."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Profit Summary Report API
# ==========================================================

def profit_summary_report_api(
        current_user
):
    """
    Calculate estimated profit.

    Formula:

        Revenue - Cost of Goods Sold
    """

    try:


        if not can_manage_reports(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )



        report = fetch_query(

            """

            SELECT


                COALESCE(
                    SUM(
                        si.quantity *
                        (
                            si.price -
                            p.cost_price
                        )
                    ),
                    0
                )
                AS estimated_profit



            FROM sale_items si


            INNER JOIN products p


            ON si.product_id =
               p.product_id


            """

        )



        return success_response(

            report[0],

            "Profit report generated."

        )



    except Exception as error:


        return error_response(

            str(error)

        )