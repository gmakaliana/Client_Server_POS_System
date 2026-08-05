"""
GeoMaka POS Expense Service

File:
    server/modules/expenses/expense_service.py

Purpose:
    Provide business logic for expense management.

Responsibilities:
    - Create expenses.
    - Update expenses.
    - Delete expenses.
    - Retrieve expenses.
    - Calculate expense totals.

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)





# ==========================================================
# Create Expense
# ==========================================================

def create_expense(

        category_id,

        amount,

        description,

        entered_by

):
    """
    Create a new expense record.

    Args:

        category_id:
            Expense category ID.

        amount:
            Expense amount.

        description:
            Expense details.

        entered_by:
            User who entered expense.

    """


    return execute_query(

        """

        INSERT INTO expenses

        (

            category_id,

            amount,

            description,

            entered_by

        )


        VALUES

        (%s,%s,%s,%s)


        """,

        (

            category_id,

            amount,

            description,

            entered_by

        )

    )





# ==========================================================
# Get All Expenses
# ==========================================================

def get_all_expenses():

    """
    Retrieve all expenses
    with category and user information.
    """


    return fetch_query(

        """

        SELECT


            expenses.expense_id,


            expense_categories.category_name,


            expenses.expense_date,


            expenses.amount,


            expenses.description,


            users.username AS entered_by,


            expenses.created_at



        FROM expenses



        INNER JOIN expense_categories


        ON expenses.category_id =

        expense_categories.category_id




        INNER JOIN users


        ON expenses.entered_by =

        users.user_id



        ORDER BY expenses.expense_date DESC



        """

    )





# ==========================================================
# Get Expense By ID
# ==========================================================

def get_expense_by_id(
        expense_id
):

    """
    Retrieve single expense.
    """


    result = fetch_query(

        """

        SELECT *


        FROM expenses


        WHERE expense_id=%s


        """,

        (

            expense_id,

        )

    )


    if result:


        return result[0]


    return None





# ==========================================================
# Update Expense
# ==========================================================

def update_expense(

        expense_id,

        category_id,

        amount,

        description

):

    """
    Update existing expense.
    """


    return execute_query(

        """

        UPDATE expenses


        SET

            category_id=%s,

            amount=%s,

            description=%s



        WHERE expense_id=%s



        """,

        (

            category_id,

            amount,

            description,

            expense_id

        )

    )





# ==========================================================
# Delete Expense
# ==========================================================

def delete_expense(
        expense_id
):

    """
    Delete expense record.
    """


    return execute_query(

        """

        DELETE FROM expenses


        WHERE expense_id=%s


        """,

        (

            expense_id,

        )

    )





# ==========================================================
# Search Expenses
# ==========================================================

def search_expenses(
        keyword
):

    """
    Search expenses by:

    - Category
    - Description
    - User
    """


    return fetch_query(

        """

        SELECT


            expenses.expense_id,


            expense_categories.category_name,


            expenses.amount,


            expenses.description,


            users.username,


            expenses.expense_date



        FROM expenses



        INNER JOIN expense_categories


        ON expenses.category_id =

        expense_categories.category_id




        INNER JOIN users


        ON expenses.entered_by =

        users.user_id




        WHERE


            expense_categories.category_name

            ILIKE %s



            OR expenses.description

            ILIKE %s



            OR users.username

            ILIKE %s




        ORDER BY expenses.expense_date DESC



        """,

        (

            f"%{keyword}%",

            f"%{keyword}%",

            f"%{keyword}%"

        )

    )





# ==========================================================
# Get Total Expenses
# ==========================================================

def get_total_expenses():

    """
    Calculate total expenses.
    """


    result = fetch_query(

        """

        SELECT


            COALESCE(

                SUM(amount),

                0

            )

            AS total_expenses



        FROM expenses



        """

    )


    if result:


        return result[0][
            "total_expenses"
        ]


    return 0





# ==========================================================
# Get Daily Expenses
# ==========================================================

def get_daily_expenses():

    """
    Calculate today's expenses.
    """


    return fetch_query(

        """

        SELECT


            COUNT(*) AS expense_count,


            COALESCE(

                SUM(amount),

                0

            )

            AS total_amount



        FROM expenses



        WHERE DATE(expense_date)

        = CURRENT_DATE



        """

    )





# ==========================================================
# Get Expenses By Date Range
# ==========================================================

def get_expenses_by_date_range(

        start_date,

        end_date

):

    """
    Retrieve expenses between dates.
    """


    return fetch_query(

        """

        SELECT


            expense_id,


            category_id,


            amount,


            description,


            expense_date,


            entered_by



        FROM expenses



        WHERE expense_date

        BETWEEN %s AND %s



        ORDER BY expense_date DESC



        """,

        (

            start_date,

            end_date

        )

    )