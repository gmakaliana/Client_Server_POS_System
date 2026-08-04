"""
GeoMaka POS Shared Events

File:
    shared/events.py

Purpose:
    Define real-time communication events
    shared between client and server.

Responsibilities:
    - Define WebSocket event names.
    - Create standard event structures.
    - Maintain consistent communication format.

Company:
    GeoMaka Technologies
"""


from datetime import datetime


from shared.constants import (
    EVENT_LOGIN,
    EVENT_LOGOUT,
    EVENT_PRODUCT_UPDATED,
    EVENT_STOCK_UPDATED,
    EVENT_SERVER_MESSAGE
)





# ==========================================================
# Event Types
# ==========================================================

LOGIN_EVENT = EVENT_LOGIN

LOGOUT_EVENT = EVENT_LOGOUT

PRODUCT_UPDATED_EVENT = EVENT_PRODUCT_UPDATED

STOCK_UPDATED_EVENT = EVENT_STOCK_UPDATED

SERVER_MESSAGE_EVENT = EVENT_SERVER_MESSAGE





# ==========================================================
# Create Event
# ==========================================================

def create_event(
        event_type,
        data=None
):
    """
    Create a standard GeoMaka POS event.

    Args:

        event_type (str):
            Event name.

        data (dict):
            Event information.

    Returns:

        dict:
            Event object.

    """


    return {

        "event":
            event_type,


        "data":
            data or {},


        "timestamp":
            datetime.now().isoformat()

    }





# ==========================================================
# Authentication Events
# ==========================================================

def user_login_event(
        user
):
    """
    Create user login event.

    Used for:
        - Audit.
        - Online user tracking.
    """

    return create_event(

        LOGIN_EVENT,

        {

            "user_id":
                user.get("user_id"),


            "username":
                user.get("username"),


            "role":
                user.get("role")

        }

    )





def user_logout_event(
        user_id
):
    """
    Create user logout event.
    """

    return create_event(

        LOGOUT_EVENT,

        {

            "user_id":
                user_id

        }

    )





# ==========================================================
# Inventory Events
# ==========================================================

def product_updated_event(
        product_id
):
    """
    Create product update event.
    """

    return create_event(

        PRODUCT_UPDATED_EVENT,

        {

            "product_id":
                product_id

        }

    )





def stock_updated_event(
        product_id,
        quantity
):
    """
    Create stock update event.
    """

    return create_event(

        STOCK_UPDATED_EVENT,

        {

            "product_id":
                product_id,


            "quantity":
                quantity

        }

    )





# ==========================================================
# Server Message Event
# ==========================================================

def server_message_event(
        message
):
    """
    Create general server message event.
    """

    return create_event(

        SERVER_MESSAGE_EVENT,

        {

            "message":
                message

        }

    )