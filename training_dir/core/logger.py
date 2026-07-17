import logging

from enum import Enum
from pydantic import BaseModel

from typing import Dict, Any


def get_logger(name: str) -> logging.Logger:
    
    logger = logging.getLogger(name)

    if not logger.handlers:
        
        handler = logging.StreamHandler()

        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

        handler.setFormatter(formatter)

        logger.addHandler(handler)
        
        logger.setLevel(logging.INFO)

    return logger


