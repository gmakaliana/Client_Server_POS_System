"""
GeoMaka POS Communication Protocol

File:
    shared/protocol.py

Purpose:
    Define the standard communication
    format between client and server.

Responsibilities:
    - Create client requests.
    - Create server responses.
    - Maintain consistent message format.
    - Handle communication errors.

Company:
    GeoMaka Technologies
"""



from datetime import datetime



from shared.constants import (
    STATUS_SUCCESS,
    STATUS_FAILED,
    STATUS_ERROR
)





# ==========================================================
# Create Client Request
# ==========================================================

def create_request(
        action,
        data=None,
        user_id=None
):
    """
    Create standard client request.

    Args:

        action (str):
            Requested operation.

        data (dict):
            Request data.

        user_id:
            Logged-in user ID.

    Returns:

        dict
    """


    return {

        "action":
            action,


        "user_id":
            user_id,


        "data":
            data or {},


        "timestamp":
            datetime.now().isoformat()

    }





# ==========================================================
# Create Successful Response
# ==========================================================

def success_response(
        data=None,
        message=""
):
    """
    Create successful server response.

    Returns:
        dict
    """


    return {

        "status":
            STATUS_SUCCESS,


        "message":
            message,


        "data":
            data or {},


        "timestamp":
            datetime.now().isoformat()

    }





# ==========================================================
# Create Failed Response
# ==========================================================

def failed_response(
        message=""
):
    """
    Create failed response.

    Returns:
        dict
    """


    return {

        "status":
            STATUS_FAILED,


        "message":
            message,


        "data":
            {},


        "timestamp":
            datetime.now().isoformat()

    }





# ==========================================================
# Create Error Response
# ==========================================================

def error_response(
        message=""
):
    """
    Create system error response.

    Used when:
        - Database error.
        - Server exception.
        - Unexpected failure.

    Returns:
        dict
    """


    return {

        "status":
            STATUS_ERROR,


        "message":
            message,


        "data":
            {},


        "timestamp":
            datetime.now().isoformat()

    }





# ==========================================================
# Validate Request
# ==========================================================

def validate_request(
        request
):
    """
    Validate incoming client request.

    Required fields:
        - action
        - data

    Returns:
        bool
    """


    if not isinstance(
        request,
        dict
    ):

        return False



    if "action" not in request:

        return False



    if "data" not in request:

        return False



    return True





# ==========================================================
# Extract Request Information
# ==========================================================

def get_request_action(
        request
):
    """
    Return requested action.
    """

    return request.get(
        "action"
    )





def get_request_data(
        request
):
    """
    Return request data.
    """

    return request.get(
        "data",
        {}
    )





def get_request_user(
        request
):
    """
    Return requesting user ID.
    """

    return request.get(
        "user_id"
    )