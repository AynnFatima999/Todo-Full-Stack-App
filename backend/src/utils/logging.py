import logging
from datetime import datetime
import os

# Create logs directory if it doesn't exist
if not os.path.exists('logs'):
    os.makedirs('logs')

# Create logger
logger = logging.getLogger("todo_app")
logger.setLevel(logging.INFO)

# Create file handler which logs even debug messages
fh = logging.FileHandler(f'logs/todo_app_{datetime.now().strftime("%Y%m%d")}.log')
fh.setLevel(logging.DEBUG)

# Create console handler with a higher log level
ch = logging.StreamHandler()
ch.setLevel(logging.INFO)

# Create formatter and add it to the handlers
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
fh.setFormatter(formatter)
ch.setFormatter(formatter)

# Add the handlers to the logger
logger.addHandler(fh)
logger.addHandler(ch)

def get_logger(name: str = None):
    """
    Get a logger instance with the specified name.
    If no name is provided, returns the default logger.
    """
    if name:
        return logging.getLogger(name)
    return logger