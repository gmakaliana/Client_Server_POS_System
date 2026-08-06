"""
GeoMaka POS WebSocket Manager

File:
    server/websocket/websocket_manager.py

Purpose:
    Manage WebSocket communication between
    GeoMaka POS Clients and Server.

Company:
    GeoMaka Technologies
"""


from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)


import json



from server.auth.authentication import (
    authenticate_user
)


from server.auth.password_utils import (
    verify_password,
    hash_password
)


from server.database.db import (
    fetch_query,
    execute_query
)





# ==========================================================
# Create Router
# ==========================================================

websocket_router = APIRouter()





# ==========================================================
# Connection Manager
# ==========================================================

class ConnectionManager:


    def __init__(self):

        self.connections = []





    async def connect(
            self,
            websocket: WebSocket
    ):


        await websocket.accept()


        self.connections.append(
            websocket
        )


        print(
            "WebSocket client connected."
        )





    def disconnect(
            self,
            websocket: WebSocket
    ):


        if websocket in self.connections:


            self.connections.remove(
                websocket
            )


        print(
            "WebSocket client disconnected."
        )





    async def send_message(
            self,
            websocket,
            message
    ):


        await websocket.send_json(
            message
        )





    async def broadcast(
            self,
            message
    ):


        for connection in self.connections:


            try:


                await connection.send_json(
                    message
                )


            except Exception:


                self.disconnect(
                    connection
                )







# ==========================================================
# Manager Instance
# ==========================================================

manager = ConnectionManager()







# ==========================================================
# WebSocket Endpoint
# ==========================================================

@websocket_router.websocket("/ws")
async def websocket_endpoint(
        websocket: WebSocket
):


    await manager.connect(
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


                await manager.send_message(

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


                username = message.get(
                    "username"
                )


                password = message.get(
                    "password"
                )



                print(
                    "Login attempt:",
                    username
                )



                user = authenticate_user(

                    username,

                    password

                )



                if user == "inactive":


                    await manager.send_message(

                        websocket,

                        {

                            "status":
                                "inactive"

                        }

                    )



                elif user:


                    print(
                        "Login successful:",
                        username
                    )


                    await manager.send_message(

                        websocket,

                        {

                            "status":
                                "success",

                            "user":
                                user

                        }

                    )



                else:


                    print(
                        "Login failed:",
                        username
                    )


                    await manager.send_message(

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



                print(
                    "Password change request:",
                    user_id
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


                    await manager.send_message(

                        websocket,

                        {

                            "status":
                                "failed",

                            "message":
                                "User not found."

                        }

                    )


                    continue





                user = users[0]





                if not verify_password(

                    current_password,

                    user["password_hash"]

                ):


                    await manager.send_message(

                        websocket,

                        {

                            "status":
                                "failed",

                            "message":
                                "Current password is incorrect."

                        }

                    )


                    continue





                execute_query(

                    """

                    UPDATE users

                    SET

                        password_hash = %s,

                        must_change_password = FALSE,

                        last_password_change = CURRENT_TIMESTAMP


                    WHERE user_id = %s


                    """,

                    (

                        hash_password(
                            new_password
                        ),

                        user_id

                    )

                )





                print(
                    "Password updated:",
                    user_id
                )





                await manager.send_message(

                    websocket,

                    {

                        "status":
                            "success",

                        "message":
                            "Password changed successfully."

                    }

                )


                continue







            # ==================================================
            # LOGOUT
            # ==================================================

            if action == "logout":


                await manager.send_message(

                    websocket,

                    {

                        "status":
                            "success",

                        "message":
                            "Logout received."

                    }

                )


                continue







            # ==================================================
            # UNKNOWN REQUEST
            # ==================================================

            await manager.send_message(

                websocket,

                {

                    "status":
                        "error",

                    "message":
                        "Unknown action."

                }

            )







    except WebSocketDisconnect:


        manager.disconnect(
            websocket
        )





    except Exception as error:


        print(
            "WebSocket Error:",
            error
        )


        manager.disconnect(
            websocket
        )









# ==========================================================
# Broadcast Event
# ==========================================================

async def broadcast_event(
        event_type,
        data
):


    await manager.broadcast(

        {

            "event":
                event_type,

            "data":
                data

        }

    )