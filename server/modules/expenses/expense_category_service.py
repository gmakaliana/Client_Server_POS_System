"""
GeoMaka POS Expense Category Service

File:
server/modules/expenses/expense_category_service.py

Purpose:
Provide business logic for expense categories.

Responsibilities:

- Create expense categories.
- Update expense categories.
- Delete expense categories.
- Retrieve expense categories.
- Search expense categories.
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
# Create Expense Category
# ==========================================================

def create_expense_category(
    requester,
    category_name,
    description=None
):
    """
    Create a new expense category.

    Examples:

        Electricity
        Transport
        Rent
        Salaries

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

        if not can_add_expense(
            requester
        ):

            return permission_denied()


        # ==================================================
        # Validate Category Name
        # ==================================================

        if not category_name:

            return {
                "success": False,
                "message":
                    "Category name is required."
            }


        category_name = category_name.strip()


        if not category_name:

            return {
                "success": False,
                "message":
                    "Category name is required."
            }


        # ==================================================
        # Check Duplicate Category
        # ==================================================

        existing = fetch_query(

            """

            SELECT

                category_id

            FROM expense_categories

            WHERE category_name = %s

            LIMIT 1

            """,

            (
                category_name,
            )

        )


        if existing:

            return {
                "success": False,
                "message":
                    "Category already exists."
            }


        # ==================================================
        # Create Category
        # ==================================================

        result = execute_query(

            """

            INSERT INTO expense_categories

            (

                category_name,

                description

            )

            VALUES

            (%s, %s)

            """,

            (

                category_name,

                description

            )

        )


        return result


    except Exception as error:

        print(
            "Create expense category error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# Get All Expense Categories
# ==========================================================

def get_all_expense_categories(
    requester
):
    """
    Retrieve all expense categories.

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
        # Retrieve Categories
        # ==================================================

        return fetch_query(

            """

            SELECT

                category_id,

                category_name,

                description,

                created_at

            FROM expense_categories

            ORDER BY category_name ASC

            """

        )


    except Exception as error:

        print(
            "Get expense categories error:",
            error
        )

        return []


# ==========================================================
# Get Category By ID
# ==========================================================

def get_expense_category_by_id(
    requester,
    category_id
):
    """
    Retrieve a single expense category.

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
        # Retrieve Category
        # ==================================================

        result = fetch_query(

            """

            SELECT *

            FROM expense_categories

            WHERE category_id = %s

            LIMIT 1

            """,

            (
                category_id,
            )

        )


        if result:

            return result[0]


        return None


    except Exception as error:

        print(
            "Get expense category error:",
            error
        )

        return None


# ==========================================================
# Update Expense Category
# ==========================================================

def update_expense_category(
    requester,
    category_id,
    category_name,
    description=None
):
    """
    Update category information.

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
        # Validate Category Name
        # ==================================================

        if not category_name:

            return {
                "success": False,
                "message":
                    "Category name is required."
            }


        category_name = category_name.strip()


        if not category_name:

            return {
                "success": False,
                "message":
                    "Category name is required."
            }


        # ==================================================
        # Check Category Exists
        # ==================================================

        existing_category = fetch_query(

            """

            SELECT

                category_id,

                category_name

            FROM expense_categories

            WHERE category_id = %s

            LIMIT 1

            """,

            (
                category_id,
            )

        )


        if not existing_category:

            return {
                "success": False,
                "message":
                    "Category not found."
            }


        # ==================================================
        # Check Duplicate Category Name
        # ==================================================

        duplicate = fetch_query(

            """

            SELECT

                category_id

            FROM expense_categories

            WHERE category_name = %s

            AND category_id <> %s

            LIMIT 1

            """,

            (

                category_name,

                category_id

            )

        )


        if duplicate:

            return {
                "success": False,
                "message":
                    "Category already exists."
            }


        # ==================================================
        # Update Category
        # ==================================================

        result = execute_query(

            """

            UPDATE expense_categories

            SET

                category_name = %s,

                description = %s

            WHERE category_id = %s

            """,

            (

                category_name,

                description,

                category_id

            )

        )


        return result


    except Exception as error:

        print(
            "Update expense category error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# Delete Expense Category
# ==========================================================

def delete_expense_category(
    requester,
    category_id
):
    """
    Delete an expense category.

    A category cannot be deleted if it is already
    being used by an expense.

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
        # Check Category Exists
        # ==================================================

        category = fetch_query(

            """

            SELECT

                category_id

            FROM expense_categories

            WHERE category_id = %s

            LIMIT 1

            """,

            (
                category_id,
            )

        )


        if not category:

            return {
                "success": False,
                "message":
                    "Category not found."
            }


        # ==================================================
        # Check Whether Category Is Used
        # ==================================================

        used = fetch_query(

            """

            SELECT

                expense_id

            FROM expenses

            WHERE category_id = %s

            LIMIT 1

            """,

            (
                category_id,
            )

        )


        if used:

            return {
                "success": False,
                "message":
                    "Category is already used by expenses."
            }


        # ==================================================
        # Delete Category
        # ==================================================

        result = execute_query(

            """

            DELETE FROM expense_categories

            WHERE category_id = %s

            """,

            (
                category_id,
            )

        )


        return result


    except Exception as error:

        print(
            "Delete expense category error:",
            error
        )

        return {
            "success": False,
            "message": str(error)
        }


# ==========================================================
# Search Expense Categories
# ==========================================================

def search_expense_categories(
    requester,
    keyword
):
    """
    Search expense categories.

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
        # Search Categories
        # ==========================================================

        keyword = keyword or ""


        return fetch_query(

            """

            SELECT

                category_id,

                category_name,

                description

            FROM expense_categories

            WHERE category_name ILIKE %s

            OR description ILIKE %s

            ORDER BY category_name ASC

            """,

            (

                f"%{keyword}%",

                f"%{keyword}%"

            )

        )


    except Exception as error:

        print(
            "Search expense categories error:",
            error
        )

        return []


# ==========================================================
# Count Categories
# ==========================================================

def count_expense_categories(
    requester
):
    """
    Return total expense categories.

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
        # Count Categories
        # ==================================================

        result = fetch_query(

            """

            SELECT

                COUNT(*) AS total

            FROM expense_categories

            """

        )


        if result:

            return result[0]["total"]


        return 0


    except Exception as error:

        print(
            "Count expense categories error:",
            error
        )

        return 0