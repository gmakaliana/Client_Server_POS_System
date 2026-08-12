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
- Search expenses.
- Calculate expense totals.
- Enforce expense permissions.

Company:
GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)


from server.auth.permissions import (
    can_access_expenses,
    can_add_expense,
    can_edit_expense,
    can_delete_expense,
    permission_denied
)


# ==========================================================
# Create Expense
# ==========================================================

def create_expense(
    requester,
    category_id,
    amount,
    description,
    entered_by
):
    """
    Create a new expense record.

    Args:
        requester:
            Authenticated user making the request.

        category_id:
            Expense category ID.

        amount:
            Expense amount.

        description:
            Expense details.

        entered_by:
            User ID recorded as the person
            who entered the expense.

    Returns:
        dict:
            Success or permission response.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_add_expense(
            requester
        ):

            return permission_denied()


        # ==================================================
        # Create Expense
        # ==================================================

        result = execute_query(

            """

            INSERT INTO expenses

            (

                category_id,

                amount,

                description,

                entered_by

            )

            VALUES

            (%s, %s, %s, %s)

            """,

            (

                category_id,

                amount,

                description,

                entered_by

            )

        )


        return result


    except Exception as error:

        print(
            "Create expense error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# Get All Expenses
# ==========================================================

def get_all_expenses(
    requester
):
    """
    Retrieve all expenses with category
    and user information.

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_access_expenses(
            requester
        ):

            return []


        # ==================================================
        # Retrieve Expenses
        # ==================================================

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

            ORDER BY
                expenses.expense_date DESC

            """

        )


    except Exception as error:

        print(
            "Get all expenses error:",
            error
        )

        return []


# ==========================================================
# Get Expense By ID
# ==========================================================

def get_expense_by_id(
    requester,
    expense_id
):
    """
    Retrieve a single expense.

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_access_expenses(
            requester
        ):

            return None


        # ==================================================
        # Retrieve Expense
        # ==================================================

        result = fetch_query(

            """

            SELECT *

            FROM expenses

            WHERE expense_id = %s

            LIMIT 1

            """,

            (
                expense_id,
            )

        )


        if result:

            return result[0]


        return None


    except Exception as error:

        print(
            "Get expense by id error:",
            error
        )

        return None


# ==========================================================
# Update Expense
# ==========================================================

def update_expense(
    requester,
    expense_id,
    category_id,
    amount,
    description
):
    """
    Update an existing expense.

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_edit_expense(
            requester
        ):

            return permission_denied()


        # ==================================================
        # Check Expense Exists
        # ==================================================

        existing = get_expense_by_id(
            requester,
            expense_id
        )


        if not existing:

            return {
                "success": False,
                "message": "Expense not found."
            }


        # ==================================================
        # Update Expense
        # ==================================================

        result = execute_query(

            """

            UPDATE expenses

            SET

                category_id = %s,

                amount = %s,

                description = %s

            WHERE expense_id = %s

            """,

            (

                category_id,

                amount,

                description,

                expense_id

            )

        )


        return result


    except Exception as error:

        print(
            "Update expense error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# Delete Expense
# ==========================================================

def delete_expense(
    requester,
    expense_id
):
    """
    Delete an expense record.

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_delete_expense(
            requester
        ):

            return permission_denied()


        # ==================================================
        # Check Expense Exists
        # ==================================================

        existing = get_expense_by_id(
            requester,
            expense_id
        )


        if not existing:

            return {
                "success": False,
                "message": "Expense not found."
            }


        # ==================================================
        # Delete Expense
        # ==================================================

        result = execute_query(

            """

            DELETE FROM expenses

            WHERE expense_id = %s

            """,

            (
                expense_id,
            )

        )


        return result


    except Exception as error:

        print(
            "Delete expense error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# Search Expenses
# ==========================================================

def search_expenses(
    requester,
    keyword
):
    """
    Search expenses by:

    - Category
    - Description
    - User

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_access_expenses(
            requester
        ):

            return []


        # ==================================================
        # Search Expenses
        # ==================================================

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

            ORDER BY
                expenses.expense_date DESC

            """,

            (

                f"%{keyword}%",

                f"%{keyword}%",

                f"%{keyword}%"

            )

        )


    except Exception as error:

        print(
            "Search expenses error:",
            error
        )

        return []


# ==========================================================
# Get Total Expenses
# ==========================================================

def get_total_expenses(
    requester
):
    """
    Calculate total expenses.

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_access_expenses(
            requester
        ):

            return 0


        # ==================================================
        # Calculate Total
        # ==================================================

        result = fetch_query(

            """

            SELECT

                COALESCE(
                    SUM(amount),
                    0
                ) AS total_expenses

            FROM expenses

            """

        )


        if result:

            return result[0][
                "total_expenses"
            ]


        return 0


    except Exception as error:

        print(
            "Get total expenses error:",
            error
        )

        return 0


# ==========================================================
# Get Daily Expenses
# ==========================================================

def get_daily_expenses(
    requester
):
    """
    Calculate today's expenses.

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_access_expenses(
            requester
        ):

            return []


        # ==================================================
        # Calculate Daily Expenses
        # ==================================================

        return fetch_query(

            """

            SELECT

                COUNT(*) AS expense_count,

                COALESCE(
                    SUM(amount),
                    0
                ) AS total_amount

            FROM expenses

            WHERE DATE(expense_date)
                = CURRENT_DATE

            """

        )


    except Exception as error:

        print(
            "Get daily expenses error:",
            error
        )

        return []


# ==========================================================
# Get Expenses By Date Range
# ==========================================================

def get_expenses_by_date_range(
    requester,
    start_date,
    end_date
):
    """
    Retrieve expenses between dates.

    Access:
        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        # ==================================================
        # Check Permission
        # ==================================================

        if not can_access_expenses(
            requester
        ):

            return []


        # ==================================================
        # Retrieve Expenses
        # ==================================================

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

            ORDER BY
                expense_date DESC

            """,

            (

                start_date,

                end_date

            )

        )


    except Exception as error:

        print(
            "Get expenses by date range error:",
            error
        )

        return []