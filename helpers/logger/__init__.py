# 2 Handlers

import logging
from logging.handlers import RotatingFileHandler
from logging import StreamHandler
from flask import current_app

from helpers.application import app

# logger = app.logger
# logger =  current_app.logger

logger = logging.getLogger(__name__)

logger.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

# Terminal
streamHandler = StreamHandler()  # Log messages to console
streamHandler.setFormatter(formatter)
logger.addHandler(streamHandler)

# Arquivo - Rotação autmática.
fileHandler = RotatingFileHandler('app.log', maxBytes=10000, backupCount=3)
fileHandler.setFormatter(formatter)
logger.addHandler(fileHandler)
