# config/constants.py
"""
Módulo para almacenar constantes globales del sistema.
"""

# Formatos de audio soportados
SUPPORTED_FORMATS = [".mp3", ".wav", ".flac", ".m4a", ".aac"]

# Especificaciones para la estructura de carpetas de Pioneer
PIONEER_STRUCTURE = {
    "max_folder_depth": 3,
    "forbidden_chars": ['<', '>', ':', '"', '/', '\\', '|', '?', '*'],
    "max_filename_length": 255,
    "preferred_formats": ["MP3", "WAV"],
    "metadata_fields": ["TITLE", "ARTIST", "BPM", "GENRE", "YEAR"]
}

# Definición de temas para los pendrives
PENDRIVE_THEMES = {
    "drive_1": {
        "name": "Décadas Clásicas (60s-90s)",
        "content": ["60s", "70s", "80s", "90s"],
        "max_size_gb": 32,
    },
    "drive_2": {
        "name": "Enganchados & Mixes",
        "content": ["mixes"],
        "max_size_gb": 32,
    },
    "drive_3": {
        "name": "Favoritos de Siempre",
        "content": ["favoritos"],
        "max_size_gb": 32,
    },
    "drive_4": {
        "name": "Música Actual (2020+)",
        "content": ["musica_actual"],
        "max_size_gb": 32,
    },
    "drive_5": {
        "name": "Eventos Especiales",
        "content": ["bodas", "corporativos", "fiestas"],
        "max_size_gb": 32,
    }
}

# Esquema de la base de datos
DATABASE_SCHEMA = """
CREATE TABLE IF NOT EXISTS audio_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT UNIQUE NOT NULL,
    file_hash TEXT NOT NULL,
    title TEXT,
    artist TEXT,
    album TEXT,
    genre TEXT,
    year INTEGER,
    bpm INTEGER,
    duration_seconds INTEGER,
    file_size_bytes INTEGER,
    bitrate INTEGER,
    format TEXT,
    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_corrupt INTEGER DEFAULT 0,
    category TEXT,
    pendrive_assignment TEXT
);

CREATE TABLE IF NOT EXISTS duplicates_removed (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    original_path TEXT,
    duplicate_path TEXT,
    removal_reason TEXT,
    date_removed TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS processing_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    files_processed INTEGER,
    duplicates_found INTEGER,
    files_categorized INTEGER,
    pendrives_generated INTEGER,
    total_processing_time_seconds INTEGER
);
"""