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

Company:
    GeoMaka Technologies
"""


from server.database.db import (
    execute_query,
    fetch_query
)





# ==========================================================
# Create Expense Category
# ==========================================================

def create_expense_category(

        category_name,

        description=None

):
    """
    Create a new expense category.

    Example:

        Electricity
        Transport
        Rent
        Salaries

    """


    # Check duplicate category

    existing = fetch_query(

        """

        SELECT category_id

        FROM expense_categories


        WHERE category_name=%s


        """,

        (

            category_name,

        )

    )


    if existing:


        return False, "Category already exists."





    result = execute_query(

        """

        INSERT INTO expense_categories

        (

            category_name,

            description

        )


        VALUES

        (%s,%s)



        """,

        (

            category_name,

            description

        )

    )


    return result, None





# ==========================================================
# Get All Expense Categories
# ==========================================================

def get_all_expense_categories():

    """
    Retrieve all categories.
    """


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





# ==========================================================
# Get Category By ID
# ==========================================================

def get_expense_category_by_id(

        category_id

):

    """
    Retrieve single category.
    """


    result = fetch_query(

        """

        SELECT *


        FROM expense_categories



        WHERE category_id=%s



        """,

        (

            category_id,

        )

    )


    if result:


        return result[0]


    return None





# ==========================================================
# Update Expense Category
# ==========================================================

def update_expense_category(

        category_id,

        category_name,

        description=None

):

    """
    Update category information.
    """


    return execute_query(

        """

        UPDATE expense_categories



        SET


            category_name=%s,


            description=%s



        WHERE category_id=%s



        """,

        (

            category_name,

            description,

            category_id

        )

    )





# ==========================================================
# Delete Expense Category
# ==========================================================

def delete_expense_category(

        category_id

):

    """
    Delete category.

    Note:
        Category cannot be deleted if
        expenses are using it.
    """


    # Check if category is used

    used = fetch_query(

        """

        SELECT expense_id


        FROM expenses



        WHERE category_id=%s



        LIMIT 1



        """,

        (

            category_id,

        )

    )


    if used:


        return False, (
            "Category is already used by expenses."
        )




    result = execute_query(

        """

        DELETE FROM expense_categories



        WHERE category_id=%s



        """,

        (

            category_id,

        )

    )


    return result, None





# ==========================================================
# Search Expense Categories
# ==========================================================

def search_expense_categories(

        keyword

):

    """
    Search categories.
    """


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





# ==========================================================
# Count Categories
# ==========================================================

def count_expense_categories():

    """
    Return total categories.
    """


    result = fetch_query(

        """

        SELECT COUNT(*) AS total


        FROM expense_categories



        """

    )


    if result:


        return result[0]["total"]


    return 0
