"""
GeoMaka POS Expenses API

File:
    server/api/expenses_api.py

Purpose:
    Handle expense-related requests
    from GeoMaka POS clients.

Responsibilities:
    - Retrieve expenses.
    - Retrieve expense categories.
    - Validate expense permissions.
    - Prepare expense responses.

Company:
    GeoMaka Technologies
"""



from server.database.db import (
    fetch_query
)


from server.auth.permissions import (
    can_manage_expenses
)


from shared.protocol import (
    success_response,
    failed_response,
    error_response
)





# ==========================================================
# Get All Expense Categories API
# ==========================================================

def get_expense_categories_api():

    """
    Retrieve available expense categories.
    """

    try:


        categories = fetch_query(

            """

            SELECT

                category_id,

                category_name,

                description,

                created_at


            FROM expense_categories


            ORDER BY category_name


            """

        )



        return success_response(

            categories,

            "Expense categories loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get All Expenses API
# ==========================================================

def get_expenses_api(
        current_user
):
    """
    Retrieve expense history.
    """

    try:

        if not can_manage_expenses(

            current_user

        ):


            return failed_response(

                "Permission denied."

            )



        expenses = fetch_query(

            """

            SELECT

                e.expense_id,

                e.expense_date,

                ec.category_name,

                e.amount,

                e.description,

                u.username AS entered_by,

                e.created_at


            FROM expenses e


            INNER JOIN expense_categories ec


            ON e.category_id =
               ec.category_id



            INNER JOIN users u


            ON e.entered_by =
               u.user_id



            ORDER BY e.expense_date DESC


            """

        )



        return success_response(

            expenses,

            "Expenses loaded."

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Get Expense By ID API
# ==========================================================

def get_expense_api(
        expense_id
):
    """
    Retrieve one expense.
    """

    try:


        expenses = fetch_query(

            """

            SELECT

                expense_id,

                category_id,

                expense_date,

                amount,

                description,

                entered_by


            FROM expenses


            WHERE expense_id=%s


            """,

            (

                expense_id,

            )

        )



        if not expenses:


            return failed_response(

                "Expense not found."

            )



        return success_response(

            expenses[0]

        )



    except Exception as error:


        return error_response(

            str(error)

        )





# ==========================================================
# Create Expense Permission API
# ==========================================================

def create_expense_api(
        current_user
):
    """
    Validate permission before creating expense.

    Actual database operation will be handled by:

        server/modules/expenses/expense_service.py

    """



    if not can_manage_expenses(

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
# Update Expense Permission API
# ==========================================================

def update_expense_api(
        current_user
):
    """
    Validate permission before updating expense.
    """



    if not can_manage_expenses(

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
# Delete Expense Permission API
# ==========================================================

def delete_expense_api(
        current_user
):
    """
    Validate permission before deleting expense.
    """



    if not can_manage_expenses(

        current_user

    ):


        return failed_response(

            "Permission denied."

        )



    return success_response(

        {},

        "Permission granted."

    )