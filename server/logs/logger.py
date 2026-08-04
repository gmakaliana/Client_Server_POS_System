"""
GeoMaka POS Server Logging System

File:
    server/logs/logger.py

Purpose:
    Provide centralized logging functionality
    for the GeoMaka POS Server.

Responsibilities:
    - Create log directory automatically.
    - Configure application logging.
    - Save logs into files.
    - Provide reusable logger functions.

Company:
    GeoMaka Technologies
"""


import os
import logging
from datetime import datetime


# Import server configuration.

from server.config import (
    LOG_DIRECTORY,
    SERVER_NAME
)



# ==========================================================
# Logger Configuration
# ==========================================================

# Log file name format.

LOG_FILE_FORMAT = "%Y-%m-%d"



# Log message format.

LOG_MESSAGE_FORMAT = (
    "%(asctime)s | "
    "%(levelname)s | "
    "%(message)s"
)



# ==========================================================
# Create Logger
# ==========================================================

def create_logger():
    """
    Create and configure the GeoMaka POS Server logger.

    Responsibilities:
        - Create logs folder if missing.
        - Create daily log file.
        - Configure logging format.

    Returns:
        logging.Logger:
            Configured application logger.
    """


    # Create logs directory if it does not exist.

    if not os.path.exists(LOG_DIRECTORY):
        os.makedirs(LOG_DIRECTORY)



    # Generate daily log filename.

    current_date = datetime.now().strftime(
        LOG_FILE_FORMAT
    )


    log_file = os.path.join(
        LOG_DIRECTORY,
        f"server_{current_date}.log"
    )



    # Create logger instance.

    logger = logging.getLogger(
        SERVER_NAME
    )



    # Prevent duplicate handlers.

    if logger.handlers:
        return logger



    # Set logging level.

    logger.setLevel(
        logging.DEBUG
    )



    # Create file handler.

    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )



    # Create formatter.

    formatter = logging.Formatter(
        LOG_MESSAGE_FORMAT
    )



    # Apply formatter.

    file_handler.setFormatter(
        formatter
    )



    # Add handler.

    logger.addHandler(
        file_handler
    )



    return logger



# ==========================================================
# Logger Helper Functions
# ==========================================================

def log_info(message):
    """
    Record an informational message.

    Args:
        message:
            Text message to save.
    """

    logger = create_logger()

    logger.info(
        message
    )



def log_warning(message):
    """
    Record a warning message.

    Args:
        message:
            Warning text to save.
    """

    logger = create_logger()

    logger.warning(
        message
    )



def log_error(message):
    """
    Record an error message.

    Args:
        message:
            Error text to save.
    """

    logger = create_logger()

    logger.error(
        message
    )



def log_critical(message):
    """
    Record a critical system error.

    Args:
        message:
            Critical error text to save.
    """

    logger = create_logger()

    logger.critical(
        message
    )