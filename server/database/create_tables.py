"""
GeoMaka POS Database Table Creation

File:
    server/database/create_tables.py

Purpose:
    Create all PostgreSQL database tables
    required by GeoMaka POS.

Responsibilities:
    - Create database tables.
    - Create default System Admin.
    - Create default settings.

Company:
    GeoMaka Technologies
"""


from datetime import datetime


from server.database.db import (
    execute_query,
    fetch_query
)


from server.auth.password_utils import (
    hash_password
)



# ==========================================================
# Create Users Table
# ==========================================================

def create_users_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS users (

        user_id SERIAL PRIMARY KEY,

        username VARCHAR(100)
        UNIQUE NOT NULL,

        password_hash TEXT
        NOT NULL,

        role VARCHAR(50)
        NOT NULL,

        first_name VARCHAR(100)
        NOT NULL,

        last_name VARCHAR(100)
        NOT NULL,

        phone VARCHAR(30),

        email VARCHAR(150),

        must_change_password BOOLEAN
        DEFAULT TRUE,

        is_active BOOLEAN
        DEFAULT TRUE,

        created_at TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,

        last_login TIMESTAMP,

        last_password_change TIMESTAMP

    )

        """
    )



# ==========================================================
# Create Default System Admin
# ==========================================================

def create_system_admin():

    existing_user = fetch_query(
        """

        SELECT user_id
        FROM users
        WHERE role = %s

        """,
        (
            "System Admin",
        )
    )


    if not existing_user:

        execute_query(
        """

        INSERT INTO users
        (
            username,
            password_hash,
            role,
            first_name,
            last_name,
            phone,
            email,
            must_change_password,
            is_active,
            last_password_change
        )

        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)

        """,

        (

            "systemadmin",

            hash_password("SystemAdmin@123"),

            "System Admin",

            "System",

            "Administrator",

            "+266 53239121",

            "makalianamphogeorge@gmail.com",

            True,

            True,

            datetime.now()

        )

    )



# ==========================================================
# Create Suppliers Table
# ==========================================================

def create_suppliers_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS suppliers (

            supplier_id SERIAL PRIMARY KEY,

            supplier_name VARCHAR(150)
            NOT NULL,

            phone VARCHAR(50),

            address TEXT,

            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP

        )

        """
    )



# ==========================================================
# Create Products Table
# ==========================================================

def create_products_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS products (

            product_id SERIAL PRIMARY KEY,


            product_name VARCHAR(150)
            NOT NULL,


            barcode VARCHAR(100)
            UNIQUE,


            cost_price NUMERIC(10,2)
            NOT NULL,


            selling_price NUMERIC(10,2)
            NOT NULL,


            quantity_in_stock INTEGER
            DEFAULT 0,


            supplier_id INTEGER,


            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,


            FOREIGN KEY(supplier_id)

            REFERENCES suppliers(supplier_id)

        )

        """
    )


# ==========================================================
# Create Sales Table
# ==========================================================

def create_sales_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS sales (

            sale_id SERIAL PRIMARY KEY,

            user_id INTEGER
            NOT NULL,

            total_amount NUMERIC(10,2)
            NOT NULL,

            discount NUMERIC(10,2)
            DEFAULT 0,

            final_amount NUMERIC(10,2)
            NOT NULL,


            sale_datetime TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,


            FOREIGN KEY(user_id)

            REFERENCES users(user_id)

        )

        """
    )



# ==========================================================
# Create Sale Items Table
# ==========================================================

def create_sale_items_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS sale_items (

            item_id SERIAL PRIMARY KEY,

            sale_id INTEGER
            NOT NULL,

            product_id INTEGER
            NOT NULL,

            quantity INTEGER
            NOT NULL,

            price NUMERIC(10,2)
            NOT NULL,

            discount NUMERIC(10,2)
            DEFAULT 0,


            FOREIGN KEY(sale_id)

            REFERENCES sales(sale_id),


            FOREIGN KEY(product_id)

            REFERENCES products(product_id)

        )

        """
    )



# ==========================================================
# Create Settings Table
# ==========================================================

def create_settings_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS settings (

            setting_id SERIAL PRIMARY KEY,

            business_name VARCHAR(150),

            business_address TEXT,

            business_phone VARCHAR(50),

            business_email VARCHAR(100),

            receipt_header TEXT,

            receipt_footer TEXT,


            receipt_number_start INTEGER
            DEFAULT 1000,


            low_stock_threshold INTEGER
            DEFAULT 5,


            installed_datetime TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,


            automatic_backup_enabled BOOLEAN
            DEFAULT TRUE,


            backup_location TEXT,


            backup_keep_count INTEGER
            DEFAULT 10

        )

        """
    )



# ==========================================================
# Create Default Settings
# ==========================================================

def create_default_settings():

    settings = fetch_query(
        """

        SELECT setting_id
        FROM settings
        LIMIT 1

        """
    )


    if not settings:

        execute_query(
            """

            INSERT INTO settings

            (
                business_name,
                receipt_header,
                receipt_footer
            )

            VALUES
            (%s,%s,%s)

            """,

            (

                "Business Name",

                "GeoMaka POS Receipt",

                "Thank You For Shopping With Us!"

            )

        )



# ==========================================================
# Create Audit Logs Table
# ==========================================================

def create_audit_logs_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS audit_logs (

            audit_id SERIAL PRIMARY KEY,

            user_id INTEGER,

            username VARCHAR(100),

            role VARCHAR(50),

            module VARCHAR(100)
            NOT NULL,

            action VARCHAR(100)
            NOT NULL,

            description TEXT,


            log_datetime TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,


            FOREIGN KEY(user_id)

            REFERENCES users(user_id)

        )

        """
    )

# ==========================================================
# Create Expense Categories Table
# ==========================================================

def create_expense_categories_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS expense_categories (

            category_id SERIAL PRIMARY KEY,

            category_name VARCHAR(100)
            UNIQUE NOT NULL,


            description TEXT,


            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP

        )

        """
    )


# ==========================================================
# Create Expenses Table
# ==========================================================

def create_expenses_table():

    execute_query(
        """

        CREATE TABLE IF NOT EXISTS expenses (

            expense_id SERIAL PRIMARY KEY,


            category_id INTEGER
            NOT NULL,


            expense_date TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,


            amount NUMERIC(10,2)
            NOT NULL,


            description TEXT,


            entered_by INTEGER
            NOT NULL,


            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,


            FOREIGN KEY(category_id)

            REFERENCES expense_categories(category_id),


            FOREIGN KEY(entered_by)

            REFERENCES users(user_id)

        )

        """
    )


# ==========================================================
# Main Table Creation Function
# ==========================================================

def create_tables():

    create_users_table()

    create_system_admin()

    create_suppliers_table()

    create_products_table()

    create_sales_table()

    create_sale_items_table()

    create_expense_categories_table()

    create_expenses_table()

    create_settings_table()

    create_default_settings()

    create_audit_logs_table()

    return True

