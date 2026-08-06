"""
GeoMaka POS Server Main Application

File:
    server/main.py

Purpose:
    Main entry point for the GeoMaka POS Server.

Responsibilities:
    - Start the server application.
    - Initialize logging.
    - Register WebSocket communication.
    - Provide server health status.

Company:
    GeoMaka Technologies
"""


import uvicorn


from fastapi import FastAPI





# ==========================================================
# Import Configuration
# ==========================================================

from server.config import (

    SERVER_NAME,

    SERVER_VERSION,

    SERVER_HOST,

    SERVER_PORT,

    DEBUG_MODE

)





# ==========================================================
# Import Logging
# ==========================================================

from server.logs.logger import (

    log_info,

    log_error

)





# ==========================================================
# Import WebSocket
# ==========================================================

from server.websocket.websocket_manager import (

    websocket_router

)







# ==========================================================
# Create FastAPI Application
# ==========================================================

app = FastAPI(

    title=SERVER_NAME,

    version=SERVER_VERSION

)









# ==========================================================
# Register WebSocket Routes
# ==========================================================

app.include_router(

    websocket_router

)











# ==========================================================
# Server Startup Event
# ==========================================================

@app.on_event("startup")
async def startup_event():

    """
    Execute tasks when server starts.
    """


    log_info(

        f"{SERVER_NAME} started successfully."

    )









# ==========================================================
# Server Shutdown Event
# ==========================================================

@app.on_event("shutdown")
async def shutdown_event():

    """
    Execute tasks when server stops.
    """


    log_info(

        f"{SERVER_NAME} stopped successfully."

    )









# ==========================================================
# Health Check Endpoint
# ==========================================================

@app.get("/")
async def server_health():

    """
    Check server status.
    """


    return {


        "company":

            "GeoMaka Technologies",


        "server":

            SERVER_NAME,


        "version":

            SERVER_VERSION,


        "status":

            "running"

    }











# ==========================================================
# Start Server
# ==========================================================

def start_server():

    """
    Start GeoMaka POS Server.
    """


    try:


        uvicorn.run(

            "server.main:app",

            host=SERVER_HOST,

            port=SERVER_PORT,

            reload=DEBUG_MODE

        )



    except Exception as error:


        log_error(

            f"Server startup failed: {error}"

        )









# ==========================================================
# Application Entry Point
# ==========================================================

if __name__ == "__main__":


    start_server()