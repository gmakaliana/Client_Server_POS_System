"""
GeoMaka POS Report Service

File:
    server/modules/reports/report_service.py

Purpose:
    Provide reporting business logic.

Responsibilities:
    - Generate sales reports.
    - Generate expense reports.
    - Generate inventory reports.
    - Generate financial summaries.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    fetch_query
)





# ==========================================================
# Daily Sales Report
# ==========================================================

def get_daily_sales_report():

    """
    Retrieve today's sales summary.
    """


    return fetch_query(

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



        WHERE DATE(sale_datetime)

        = CURRENT_DATE



        """

    )





# ==========================================================
# Sales Report By Date Range
# ==========================================================

def get_sales_report_by_date(

        start_date,

        end_date

):

    """
    Retrieve sales between dates.
    """


    return fetch_query(

        """

        SELECT


            sales.sale_id,


            users.username,


            sales.total_amount,


            sales.discount,


            sales.final_amount,


            sales.sale_datetime



        FROM sales



        INNER JOIN users



        ON sales.user_id =

        users.user_id



        WHERE DATE(sale_datetime)

        BETWEEN %s AND %s



        ORDER BY sale_datetime DESC



        """,

        (

            start_date,

            end_date

        )

    )





# ==========================================================
# Product Sales Report
# ==========================================================

def get_product_sales_report():

    """
    Show products sold and quantities.
    """


    return fetch_query(

        """

        SELECT


            products.product_name,


            SUM(sale_items.quantity)

            AS quantity_sold,


            SUM(

                sale_items.quantity *

                sale_items.price

            )

            AS total_sales



        FROM sale_items



        INNER JOIN products



        ON sale_items.product_id =

        products.product_id



        GROUP BY products.product_name



        ORDER BY quantity_sold DESC



        """

    )





# ==========================================================
# Expense Report
# ==========================================================

def get_expense_report():

    """
    Retrieve expense summary.
    """


    return fetch_query(

        """

        SELECT


            expense_categories.category_name,


            COUNT(expenses.expense_id)

            AS expense_count,


            SUM(expenses.amount)

            AS total_amount



        FROM expenses



        INNER JOIN expense_categories



        ON expenses.category_id =

        expense_categories.category_id



        GROUP BY expense_categories.category_name



        ORDER BY total_amount DESC



        """

    )





# ==========================================================
# Expense Report By Date Range
# ==========================================================

def get_expense_report_by_date(

        start_date,

        end_date

):

    """
    Retrieve expenses between dates.
    """


    return fetch_query(

        """

        SELECT


            expenses.expense_id,


            expense_categories.category_name,


            expenses.amount,


            expenses.description,


            expenses.expense_date,


            users.username



        FROM expenses



        INNER JOIN expense_categories



        ON expenses.category_id =

        expense_categories.category_id




        INNER JOIN users



        ON expenses.entered_by =

        users.user_id




        WHERE DATE(expense_date)

        BETWEEN %s AND %s



        ORDER BY expense_date DESC



        """,

        (

            start_date,

            end_date

        )

    )





# ==========================================================
# Profit Summary
# ==========================================================

def get_profit_summary():

    """
    Calculate estimated profit.

    Formula:

    Sales Revenue - Product Cost - Expenses

    """


    result = fetch_query(

        """

        SELECT


        (

            SELECT COALESCE(

                SUM(final_amount),

                0

            )

            FROM sales

        )


        -

        (

            SELECT COALESCE(

                SUM(

                    products.cost_price *

                    sale_items.quantity

                ),

                0

            )


            FROM sale_items


            INNER JOIN products


            ON sale_items.product_id =

            products.product_id

        )


        -

        (

            SELECT COALESCE(

                SUM(amount),

                0

            )

            FROM expenses

        )


        AS estimated_profit



        """

    )


    if result:

        return result[0]


    return None





# ==========================================================
# Inventory Report
# ==========================================================

def get_inventory_report():

    """
    Retrieve stock report.
    """


    return fetch_query(

        """

        SELECT


            product_name,


            quantity_in_stock,


            cost_price,


            selling_price



        FROM products



        ORDER BY quantity_in_stock ASC



        """

    )





# ==========================================================
# Low Stock Report
# ==========================================================

def get_low_stock_report(

        threshold=5

):

    """
    Retrieve low stock products.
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
# User Activity Report
# ==========================================================

def get_user_activity_report():

    """
    Retrieve user activity summary.

    Based on sales performed.
    """


    return fetch_query(

        """

        SELECT


            users.username,


            users.role,


            COUNT(sales.sale_id)

            AS sales_count,


            COALESCE(

                SUM(sales.final_amount),

                0

            )

            AS total_sales



        FROM users



        LEFT JOIN sales



        ON users.user_id =

        sales.user_id



        GROUP BY

            users.username,

            users.role



        ORDER BY total_sales DESC



        """

    )