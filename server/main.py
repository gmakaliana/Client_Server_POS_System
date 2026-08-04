"""
GeoMaka POS Server Main Application

File:
    server/main.py

Purpose:
    Main entry point for the GeoMaka POS Server.

Responsibilities:
    - Start the server application.
    - Initialize logging.
    - Register server events.
    - Provide server health status.

Company:
    GeoMaka Technologies
"""


import uvicorn

from fastapi import FastAPI


# Import server configuration.

from server.config import (
    SERVER_NAME,
    SERVER_VERSION,
    SERVER_HOST,
    SERVER_PORT,
    DEBUG_MODE
)


# Import logging functions.

from server.logs.logger import (
    log_info,
    log_error
)



# ==========================================================
# Create FastAPI Application
# ==========================================================

app = FastAPI(
    title=SERVER_NAME,
    version=SERVER_VERSION
)



# ==========================================================
# Server Startup Event
# ==========================================================

@app.on_event("startup")
async def startup_event():
    """
    Execute tasks when the server starts.

    Current responsibilities:
        - Confirm server startup.
        - Write startup information to logs.

    Future phases:
        - Connect database.
        - Load system settings.
        - Initialize services.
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
    Execute tasks when the server stops.

    Future phases:
        - Close database connections.
        - Save pending operations.
        - Shutdown services safely.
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

    Returns:
        dict:
            Current server information.
    """


    return {
        "company": "GeoMaka Technologies",
        "server": SERVER_NAME,
        "version": SERVER_VERSION,
        "status": "running"
    }



# ==========================================================
# Server Start Function
# ==========================================================

def start_server():
    """
    Start the GeoMaka POS Server.

    Uses:
        Uvicorn ASGI server.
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