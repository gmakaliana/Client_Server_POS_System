"""
GeoMaka POS WebSocket Manager

File:
server/websocket/websocket_manager.py

Purpose:
Manage WebSocket communication between
GeoMaka POS Clients and Server.

Responsibilities:

- Accept client connections.
- Receive client requests.
- Authenticate users.
- Process client actions.
- Send server responses.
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

active_connections = []



# ==========================================================
# Connect Client
# ==========================================================

async def connect_client(
    websocket: WebSocket
):
    """
    Accept new WebSocket connection.
    """

    await websocket.accept()


    active_connections.append(
        websocket
    )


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

        active_connections.remove(
            websocket
        )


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
    Send JSON message safely.
    """


    encoded_message = jsonable_encoder(
        message
    )


    await websocket.send_json(
        encoded_message
    )



# ==========================================================
# Broadcast Message
# ==========================================================

async def broadcast_message(
    message
):
    """
    Send message to all clients.
    """


    encoded_message = jsonable_encoder(
        message
    )


    disconnected = []


    for connection in active_connections:


        try:

            await connection.send_json(
                encoded_message
            )


        except Exception:

            disconnected.append(
                connection
            )



    for connection in disconnected:

        disconnect_client(
            connection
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

                        "status":
                            "error",

                        "message":
                            "Invalid JSON."

                    }

                )


                continue



            print(
                "Client request:",
                message
            )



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

                            "status":
                                "inactive"

                        }

                    )



                elif user:


                    await send_message(

                        websocket,

                        {

                            "status":
                                "success",

                            "user":
                                user

                        }

                    )



                else:


                    await send_message(

                        websocket,

                        {

                            "status":
                                "failed",

                            "message":
                                "Invalid username or password."

                        }

                    )



                continue





            # ==================================================
            # CHANGE PASSWORD
            # ==================================================

            if action == "change_password":


                user_id = message.get(
                    "user_id"
                )


                current_password = message.get(
                    "current_password"
                )


                new_password = message.get(
                    "new_password"
                )



                users = fetch_query(

                    """

                    SELECT password_hash

                    FROM users

                    WHERE user_id = %s

                    LIMIT 1

                    """,

                    (
                        user_id,
                    )

                )



                if not users:


                    await send_message(

                        websocket,

                        {

                            "status":
                                "failed",

                            "message":
                                "User not found."

                        }

                    )


                    continue



                if not verify_password(

                    current_password,

                    users[0]["password_hash"]

                ):


                    await send_message(

                        websocket,

                        {

                            "status":
                                "failed",

                            "message":
                                "Current password incorrect."

                        }

                    )


                    continue





                execute_query(

                    """

                    UPDATE users

                    SET

                        password_hash = %s,

                        must_change_password = FALSE,

                        last_password_change =
                            CURRENT_TIMESTAMP


                    WHERE user_id = %s

                    """,

                    (

                        hash_password(
                            new_password
                        ),

                        user_id

                    )

                )



                await send_message(

                    websocket,

                    {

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


                await send_message(

                    websocket,

                    {

                        "status":
                            "success",

                        "message":
                            "Logout successful."

                    }

                )


                continue





            # ==================================================
            # UNKNOWN ACTION
            # ==================================================

            await send_message(

                websocket,

                {

                    "status":
                        "error",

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
    Broadcast server event.
    """


    await broadcast_message(

        {

            "event":
                event_type,

            "data":
                data

        }

    )