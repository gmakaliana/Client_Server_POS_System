"""
GeoMaka POS WebSocket Manager

File:
server/websocket/websocket_manager.py

Purpose:
Manage WebSocket communication between
GeoMaka POS Clients and Server.

Responsibilities:

- Accept client connections.
- Authenticate users.
- Maintain sessions.
- Route requests.
- Enforce authentication.
- Send responses.
- Broadcast events.

Company:
GeoMaka Technologies
"""


from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)

from fastapi.encoders import jsonable_encoder

import json



# ==========================================================
# Authentication
# ==========================================================

from server.auth.authentication import (
    authenticate_user
)


from server.auth.password_utils import (
    verify_password,
    hash_password
)



# ==========================================================
# Database
# ==========================================================

from server.database.db import (
    fetch_query,
    execute_query
)



# ==========================================================
# API Modules
# ==========================================================

from server.api.users_api import (
    handle_users_request
)



# ==========================================================
# Router
# ==========================================================

websocket_router = APIRouter()



# ==========================================================
# Active Connections
# ==========================================================

active_connections = {}



# ==========================================================
# Connect Client
# ==========================================================

async def connect_client(
    websocket: WebSocket
):
    """
    Accept WebSocket connection.
    """


    print(
        "WebSocket handshake received."
    )


    await websocket.accept()


    active_connections[websocket] = None


    print(
        "WebSocket client connected."
    )



# ==========================================================
# Disconnect Client
# ==========================================================

def disconnect_client(
    websocket: WebSocket
):
    """
    Remove disconnected client.
    """


    if websocket in active_connections:

        del active_connections[websocket]


    print(
        "WebSocket client disconnected."
    )



# ==========================================================
# Send Message
# ==========================================================

async def send_message(
    websocket,
    message
):
    """
    Send JSON response.
    """


    await websocket.send_json(

        jsonable_encoder(
            message
        )

    )



# ==========================================================
# Get Current User
# ==========================================================

def get_current_user(
    websocket
):
    """
    Return logged-in user.
    """


    return active_connections.get(
        websocket
    )



# ==========================================================
# WebSocket Endpoint
# ==========================================================

@websocket_router.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket
):

    await connect_client(
        websocket
    )


    try:

        while True:


            data = await websocket.receive_text()



            try:

                message = json.loads(
                    data
                )

            except Exception:


                await send_message(

                    websocket,

                    {

                        "success": False,

                        "status": "failed",

                        "message":
                            "Invalid JSON request."

                    }

                )


                continue



            action = message.get(
                "action"
            )



            # ==================================================
            # LOGIN
            # ==================================================

            if action == "login":


                user = authenticate_user(

                    message.get(
                        "username"
                    ),

                    message.get(
                        "password"
                    )

                )



                if user == "inactive":


                    await send_message(

                        websocket,

                        {

                            "success": False,

                            "status":
                                "inactive",

                            "message":
                                "Account inactive."

                        }

                    )


                    continue




                if not user:


                    await send_message(

                        websocket,

                        {

                            "success": False,

                            "status":
                                "failed",

                            "message":
                                "Invalid credentials."

                        }

                    )


                    continue




                active_connections[websocket] = user



                await send_message(

                    websocket,

                    {

                        "success": True,

                        "status":
                            "success",

                        "user":
                            user

                    }

                )


                continue





            # ==================================================
            # Require Authentication
            # ==================================================

            current_user = get_current_user(
                websocket
            )



            if not current_user:


                await send_message(

                    websocket,

                    {

                        "success": False,

                        "status":
                            "failed",

                        "message":
                            "Login required."

                    }

                )


                continue





            # ==================================================
            # CHANGE PASSWORD
            # ==================================================

            if action == "change_password":


                user_id = current_user.get(
                    "user_id"
                )



                users = fetch_query(

                    """

                    SELECT password_hash

                    FROM users

                    WHERE user_id=%s

                    """,

                    (
                        user_id,
                    )

                )



                if not users:


                    await send_message(

                        websocket,

                        {

                            "success":False,

                            "status":
                                "failed",

                            "message":
                                "User not found."

                        }

                    )


                    continue




                if not verify_password(

                    message.get(
                        "current_password"
                    ),

                    users[0][
                        "password_hash"
                    ]

                ):


                    await send_message(

                        websocket,

                        {

                            "success":False,

                            "status":
                                "failed",

                            "message":
                                "Incorrect password."

                        }

                    )


                    continue




                execute_query(

                    """

                    UPDATE users

                    SET

                    password_hash=%s,

                    must_change_password=FALSE,

                    last_password_change=
                    CURRENT_TIMESTAMP


                    WHERE user_id=%s

                    """,

                    (

                        hash_password(

                            message.get(
                                "new_password"
                            )

                        ),

                        user_id

                    )

                )



                await send_message(

                    websocket,

                    {

                        "success":True,

                        "status":
                            "success",

                        "message":
                            "Password changed."

                    }

                )


                continue





            # ==================================================
            # USER MANAGEMENT
            # ==================================================

            if action in [

                "get_users",

                "create_user",

                "update_user",

                "reset_password",

                "toggle_user_status",

                "delete_user"

            ]:


                message[
                    "current_user"
                ] = current_user



                response = handle_users_request(
                    message
                )



                await send_message(

                    websocket,

                    response

                )


                continue





            # ==================================================
            # LOGOUT
            # ==================================================

            if action == "logout":


                active_connections[
                    websocket
                ] = None



                await send_message(

                    websocket,

                    {

                        "success": True,

                        "status":
                            "success",

                        "message":
                            "Logout successful."

                    }

                )


                continue





            # ==================================================
            # Unknown Request
            # ==================================================

            await send_message(

                websocket,

                {

                    "success":False,

                    "status":
                        "failed",

                    "message":
                        "Unknown action."

                }

            )





    except WebSocketDisconnect:


        disconnect_client(
            websocket
        )



    except Exception as error:


        print(

            "WebSocket Error:",

            error

        )


        disconnect_client(
            websocket
        )





# ==========================================================
# Broadcast Event
# ==========================================================

async def broadcast_event(
    event_type,
    data
):
    """
    Send event to all connected clients.
    """


    for websocket in list(
        active_connections.keys()
    ):


        try:


            await send_message(

                websocket,

                {

                    "event":
                        event_type,

                    "data":
                        data

                }

            )


        except Exception as error:


            print(

                "Broadcast error:",

                error

            )