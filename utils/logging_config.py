# utils/logging_config.py
"""
Configuración centralizada del sistema de logging.
"""
import logging
from config.settings import LOG_LEVEL

def setup_logging():
    """
    Configura un sistema de logging dual para consola y archivo.
    """
    logging.basicConfig(
        level=LOG_LEVEL,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("dj_library_manager.log", mode='w'),
            logging.StreamHandler()
        ]
    )
    logging.info("Logging configurado correctamente.")