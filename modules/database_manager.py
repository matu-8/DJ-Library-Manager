# modules/database_manager.py
"""
Módulo 7: Gestión de la base de datos SQLite.
"""
import sqlite3
import logging
from typing import List, Dict, Any
from config.settings import DATABASE_NAME
from config.constants import DATABASE_SCHEMA

logger = logging.getLogger(__name__)

class DatabaseManager:
    def __init__(self, db_name: str = DATABASE_NAME):
        self.db_name = db_name
        self.conn = None

    def connect(self):
        """Establece la conexión con la base de datos y crea las tablas si no existen."""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.conn.row_factory = sqlite3.Row
            logger.info(f"Conectado a la base de datos: {self.db_name}")
            self.create_tables()
        except sqlite3.Error as e:
            logger.error(f"Error al conectar con la base de datos: {e}")
            raise

    def create_tables(self):
        """Ejecuta el script SQL para crear el esquema de la base de datos."""
        if not self.conn:
            self.connect()
        try:
            cursor = self.conn.cursor()
            cursor.executescript(DATABASE_SCHEMA)
            self.conn.commit()
            logger.info("Tablas de la base de datos verificadas/creadas correctamente.")
        except sqlite3.Error as e:
            logger.error(f"Error al crear las tablas de la base de datos: {e}")

    def insert_audio_file(self, file_data: Dict[str, Any]):
        """Inserta o actualiza un registro de archivo de audio en la base de datos."""
        sql = """
        INSERT INTO audio_files (file_path, file_hash, title, artist, album, genre, year, bpm, duration_seconds, file_size_bytes, bitrate, format, is_corrupt)
        VALUES (:file_path, :file_hash, :title, :artist, :album, :genre, :year, :bpm, :duration_seconds, :file_size_bytes, :bitrate, :format, :is_corrupt)
        ON CONFLICT(file_path) DO UPDATE SET
            file_hash=excluded.file_hash,
            title=excluded.title,
            artist=excluded.artist,
            album=excluded.album,
            genre=excluded.genre,
            year=excluded.year,
            bpm=excluded.bpm,
            duration_seconds=excluded.duration_seconds,
            bitrate=excluded.bitrate,
            is_corrupt=excluded.is_corrupt;
        """
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, file_data)
            self.conn.commit()
        except sqlite3.Error as e:
            logger.error(f"Error al insertar/actualizar el archivo {file_data.get('file_path')}: {e}")

    def get_all_valid_files(self) -> List[Dict[str, Any]]:
        """Obtiene todos los archivos de audio válidos (no corruptos) de la base de datos."""
        sql = "SELECT * FROM audio_files WHERE is_corrupt = 0;"
        cursor = self.conn.cursor()
        cursor.execute(sql)
        return [dict(row) for row in cursor.fetchall()]

    def close(self):
        """Cierra la conexión con la base de datos."""
        if self.conn:
            self.conn.close()
            logger.info("Conexión con la base de datos cerrada.")