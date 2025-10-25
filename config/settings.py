# config/settings.py
"""
Configuraciones globales y ajustables de la aplicación.
"""
import logging

# Nombre de la base de datos
DATABASE_NAME = "dj_library.db"

# Nivel de logging
# Opciones: logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR
LOG_LEVEL = logging.DEBUG

# Umbral de similitud para detección de duplicados por metadata (0.0 a 1.0)
# Un valor más alto significa que los títulos/artistas deben ser más parecidos.
METADATA_SIMILARITY_THRESHOLD = 0.90

# Duración mínima en minutos para ser considerado un "mix" o "enganchado"
MIN_DURATION_FOR_MIX = 6

# Año a partir del cual la música se considera "actual"
CURRENT_MUSIC_YEAR_THRESHOLD = 2020