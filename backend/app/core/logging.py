from loguru import logger
import sys

# Configure loguru
logger.remove()  # Remove default
logger.add(sys.stdout, colorize=True, format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
                                            "<level>{level: <8}</level> | "
                                            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
                                            "<level>{message}</level>")

def get_logger():
    return logger
