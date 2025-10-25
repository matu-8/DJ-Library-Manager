# modules/audio_scanner.py
"""
Módulo 1: Escaneado y Análisis de Archivos de Audio.
"""
import os
import logging
from typing import List, Dict, Any, Optional
from pathlib import Path

import mutagen
from config.constants import SUPPORTED_FORMATS
from utils.audio_utils import calculate_file_hash, validate_audio_integrity

logger = logging.getLogger(__name__)

class AudioScanner:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def scan_directory(self, path: str, progress_callback=None) -> Dict[str, int]:
        """
        Escanea un directorio recursivamente en busca de archivos de audio.

        Args:
            path (str): Directorio raíz para escanear.
            progress_callback (function): Función para reportar el progreso.

        Returns:
            Dict[str, int]: Un reporte con el total de archivos encontrados y procesados.
        """
        logger.info(f"Iniciando escaneo en el directorio: {path}")
        found_files = []
        for ext in SUPPORTED_FORMATS:
            found_files.extend(Path(path).rglob(f"*{ext}"))
        
        total_files = len(found_files)
        processed_count = 0
        
        for i, file_path in enumerate(found_files):
            file_path_str = str(file_path)
            metadata = self.process_file(file_path_str)
            if metadata:
                self.db_manager.insert_audio_file(metadata)
                processed_count += 1
            if progress_callback:
                progress_callback(i + 1, total_files, f"Escaneando: {file_path.name}")

        logger.info(f"Escaneo completado. Archivos encontrados: {total_files}, procesados: {processed_count}")
        return {"found": total_files, "processed": processed_count}

    def process_file(self, file_path: str) -> Optional[Dict[str, Any]]:
        """
        Extrae metadata, calcula hash y valida un único archivo de audio.

        Args:
            file_path (str): Ruta completa al archivo.

        Returns:
            Optional[Dict[str, Any]]: Diccionario con la información del archivo o None si falla.
        """
        if not validate_audio_integrity(file_path):
            return {
                "file_path": file_path, "file_hash": "N/A", "title": None,
                "artist": None, "album": None, "genre": None, "year": None,
                "bpm": None, "duration_seconds": None, "file_size_bytes": os.path.getsize(file_path),
                "bitrate": None, "format": Path(file_path).suffix.upper()[1:], "is_corrupt": 1
            }

        try:
            audio = mutagen.File(file_path, easy=True)
            info = mutagen.File(file_path).info
            
            file_hash = calculate_file_hash(file_path)
            file_size = os.path.getsize(file_path)

            year_str = audio.get('date', [None])[0] or audio.get('originaldate', [None])[0]
            year = int(year_str.split('-')[0]) if year_str and year_str.split('-')[0].isdigit() else None
            
            bpm_str = audio.get('bpm', [None])[0]
            bpm = int(float(bpm_str)) if bpm_str else None

            metadata = {
                "file_path": file_path,
                "file_hash": file_hash,
                "title": audio.get('title', [Path(file_path).stem])[0],
                "artist": audio.get('artist', ["Desconocido"])[0],
                "album": audio.get('album', ["Desconocido"])[0],
                "genre": audio.get('genre', ["Desconocido"])[0],
                "year": year,
                "bpm": bpm,
                "duration_seconds": int(info.length),
                "file_size_bytes": file_size,
                "bitrate": int(info.bitrate / 1000) if hasattr(info, 'bitrate') else None,
                "format": Path(file_path).suffix.upper()[1:],
                "is_corrupt": 0,
            }
            return metadata
        except Exception as e:
            logger.error(f"No se pudo procesar el archivo {file_path}: {e}")
            return None