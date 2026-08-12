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
- Create expenses.
- Update expenses.
- Delete expenses.
- Validate expense permissions.
- Route requests to expense services.
- Prepare expense responses.

Company:
GeoMaka Technologies
"""


from server.modules.expenses.expense_service import (
    create_expense,
    get_all_expenses,
    get_expense_by_id,
    update_expense,
    delete_expense,
    search_expenses,
    get_total_expenses,
    get_daily_expenses,
    get_expenses_by_date_range
)


from server.modules.expenses.expense_category_service import (
    create_expense_category,
    get_all_expense_categories,
    get_expense_category_by_id,
    update_expense_category,
    delete_expense_category,
    search_expense_categories,
    count_expense_categories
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

def get_expense_categories_api(
    current_user
):
    """
    Retrieve available expense categories.

    Access:

        System Admin
        Default Admin
        Admin

    Cashier:
        No access.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        categories = get_all_expense_categories(
            current_user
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
# Get Expense Category By ID API
# ==========================================================

def get_expense_category_api(
    current_user,
    category_id
):
    """
    Retrieve one expense category.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        category = get_expense_category_by_id(

            current_user,

            category_id

        )


        if not category:

            return failed_response(
                "Expense category not found."
            )


        return success_response(
            category,
            "Expense category loaded."
        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Create Expense Category API
# ==========================================================

def create_expense_category_api(
    current_user,
    category_name,
    description=None
):
    """
    Create a new expense category.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        return create_expense_category(

            current_user,

            category_name,

            description

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Update Expense Category API
# ==========================================================

def update_expense_category_api(
    current_user,
    category_id,
    category_name,
    description=None
):
    """
    Update an expense category.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        return update_expense_category(

            current_user,

            category_id,

            category_name,

            description

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Delete Expense Category API
# ==========================================================

def delete_expense_category_api(
    current_user,
    category_id
):
    """
    Delete an expense category.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        return delete_expense_category(

            current_user,

            category_id

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Search Expense Categories API
# ==========================================================

def search_expense_categories_api(
    current_user,
    keyword
):
    """
    Search expense categories.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        categories = search_expense_categories(

            current_user,

            keyword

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
# Count Expense Categories API
# ==========================================================

def count_expense_categories_api(
    current_user
):
    """
    Return total number of expense categories.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        total = count_expense_categories(
            current_user
        )


        return success_response(

            {
                "total": total
            },

            "Expense category count loaded."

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


        expenses = get_all_expenses(
            current_user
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
    current_user,
    expense_id
):
    """
    Retrieve one expense.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        expense = get_expense_by_id(

            current_user,

            expense_id

        )


        if not expense:

            return failed_response(
                "Expense not found."
            )


        return success_response(
            expense
        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Create Expense API
# ==========================================================

def create_expense_api(
    current_user,
    category_id,
    amount,
    description,
    entered_by
):
    """
    Create a new expense.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        return create_expense(

            current_user,

            category_id,

            amount,

            description,

            entered_by

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Update Expense API
# ==========================================================

def update_expense_api(
    current_user,
    expense_id,
    category_id,
    amount,
    description
):
    """
    Update an existing expense.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        return update_expense(

            current_user,

            expense_id,

            category_id,

            amount,

            description

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Delete Expense API
# ==========================================================

def delete_expense_api(
    current_user,
    expense_id
):
    """
    Delete an existing expense.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        return delete_expense(

            current_user,

            expense_id

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Search Expenses API
# ==========================================================

def search_expenses_api(
    current_user,
    keyword
):
    """
    Search expenses.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        expenses = search_expenses(

            current_user,

            keyword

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
# Get Total Expenses API
# ==========================================================

def get_total_expenses_api(
    current_user
):
    """
    Retrieve total expense amount.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        total = get_total_expenses(
            current_user
        )


        return success_response(

            {
                "total_expenses": total
            },

            "Expense total loaded."

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Get Daily Expenses API
# ==========================================================

def get_daily_expenses_api(
    current_user
):
    """
    Retrieve today's expense summary.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        daily = get_daily_expenses(
            current_user
        )


        return success_response(

            daily,

            "Daily expenses loaded."

        )


    except Exception as error:

        return error_response(
            str(error)
        )


# ==========================================================
# Get Expenses By Date Range API
# ==========================================================

def get_expenses_by_date_range_api(
    current_user,
    start_date,
    end_date
):
    """
    Retrieve expenses between two dates.
    """

    try:

        if not can_manage_expenses(
            current_user
        ):

            return failed_response(
                "Permission denied."
            )


        expenses = get_expenses_by_date_range(

            current_user,

            start_date,

            end_date

        )


        return success_response(

            expenses,

            "Expenses loaded."

        )


    except Exception as error:

        return error_response(
            str(error)
        )
    