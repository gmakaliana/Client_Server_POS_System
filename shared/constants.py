"""
GeoMaka POS Shared Constants

File:
    shared/constants.py

Purpose:
    Store common constants shared between
    GeoMaka POS Client and Server.

Responsibilities:
    - Application information.
    - API actions.
    - Response statuses.
    - User roles.
    - System messages.

Company:
    GeoMaka Technologies
"""



# ==========================================================
# Application Information
# ==========================================================

APPLICATION_NAME = "GeoMaka POS"

COMPANY_NAME = "GeoMaka Technologies"

APPLICATION_VERSION = "1.0.0"





# ==========================================================
# Server Communication
# ==========================================================

DEFAULT_SERVER_HOST = "127.0.0.1"

DEFAULT_SERVER_PORT = 8000





# ==========================================================
# API Actions
# ==========================================================

ACTION_LOGIN = "login"

ACTION_LOGOUT = "logout"

ACTION_REGISTER = "register"

ACTION_CHANGE_PASSWORD = "change_password"

ACTION_RESET_PASSWORD = "reset_password"





# ==========================================================
# Response Status
# ==========================================================

STATUS_SUCCESS = "success"

STATUS_FAILED = "failed"

STATUS_ERROR = "error"

STATUS_INACTIVE = "inactive"

STATUS_UNAUTHORIZED = "unauthorized"





# ==========================================================
# User Roles
# ==========================================================

ROLE_SYSTEM_ADMIN = "System Admin"

ROLE_DEFAULT_ADMIN = "Default Admin"

ROLE_ADMIN = "Admin"

ROLE_CASHIER = "Cashier"



USER_ROLES = [

    ROLE_SYSTEM_ADMIN,

    ROLE_DEFAULT_ADMIN,

    ROLE_ADMIN,

    ROLE_CASHIER

]





# ==========================================================
# Modules
# ==========================================================

MODULE_USERS = "users"

MODULE_PRODUCTS = "products"

MODULE_SUPPLIERS = "suppliers"

MODULE_SALES = "sales"

MODULE_EXPENSES = "expenses"

MODULE_INVENTORY = "inventory"

MODULE_REPORTS = "reports"

MODULE_SETTINGS = "settings"

MODULE_BACKUP = "backup"

MODULE_AUDIT = "audit"





# ==========================================================
# WebSocket Events
# ==========================================================

EVENT_LOGIN = "user_login"

EVENT_LOGOUT = "user_logout"

EVENT_PRODUCT_UPDATED = "product_updated"

EVENT_STOCK_UPDATED = "stock_updated"

EVENT_SERVER_MESSAGE = "server_message"





# ==========================================================
# System Messages
# ==========================================================

MESSAGE_SERVER_ONLINE = (
    "GeoMaka POS Server is online."
)


MESSAGE_CONNECTION_FAILED = (
    "Unable to connect to GeoMaka POS Server."
)


MESSAGE_SESSION_EXPIRED = (
    "Your session has expired."
)