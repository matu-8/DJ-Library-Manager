# main.py
"""
Punto de entrada principal para la aplicación Pioneer-Ready DJ Library Manager.
"""
import logging
from utils.logging_config import setup_logging
from modules.user_interface import App

def main():
    """
    Función principal que configura el logging e inicia la aplicación.
    """
    # 1. Configurar el sistema de logging
    setup_logging()
    
    # 2. Iniciar la interfaz de usuario
    try:
        app = App()
        app.mainloop()
    except Exception as e:
        logging.critical(f"No se pudo iniciar la aplicación: {e}", exc_info=True)

if __name__ == "__main__":
    main()  

#### `requirements.txt`