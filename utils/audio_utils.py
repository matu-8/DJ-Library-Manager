# utils/audio_utils.py
"""
Utilidades específicas para el manejo y validación de archivos de audio.
"""
import hashlib
import logging
from typing import Optional

import mutagen
from mutagen.mp3 import MP3, HeaderNotFoundError
from mutagen.flac import FLAC
from mutagen.mp4 import MP4, MP4StreamInfoError

logger = logging.getLogger(__name__)

def calculate_file_hash(file_path: str) -> Optional[str]:
    """
    Calcula el hash MD5 del contenido de un archivo.

    Args:
        file_path (str): Ruta al archivo.

    Returns:
        Optional[str]: Hash MD5 en formato hexadecimal o None si hay un error.
    """
    md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                md5.update(chunk)
        return md5.hexdigest()
    except IOError as e:
        logger.error(f"No se pudo leer el archivo {file_path} para calcular el hash: {e}")
        return None

def validate_audio_integrity(file_path: str) -> bool:
    """
    Verifica que un archivo de audio no esté corrupto intentando cargar su metadata.

    Args:
        file_path (str): Ruta al archivo de audio.

    Returns:
        bool: True si el archivo es válido, False si está corrupto o no se puede leer.
    """
    try:
        audio = mutagen.File(file_path, easy=True)
        if audio is None or audio.info is None:
            logger.warning(f"Archivo corrupto o no soportado (mutagen devolvió None): {file_path}")
            return False
        # Forzar la lectura de información básica
        _ = audio.info.length
        return True
    except (HeaderNotFoundError, MP4StreamInfoError) as e:
        logger.warning(f"Archivo de audio corrupto detectado en {file_path}: {e}")
        return False
    except Exception as e:
        logger.error(f"Error inesperado al validar la integridad de {file_path}: {e}")
        return False