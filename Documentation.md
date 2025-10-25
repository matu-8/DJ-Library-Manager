# DJ-Library-Manager

Proyecto utilizando Metodología Modular para vibe coding

# PROMPT COMPLETO PARA IA DESARROLLADOR

## CONTEXTO DEL PROYECTO

Eres un desarrollador profesional especializado en aplicaciones de escritorio y procesamiento de audio. Tu tarea es desarrollar una aplicación completa llamada **"Pioneer-Ready DJ Library Manager"** basada en las especificaciones técnicas detalladas a continuación.

## ESPECIFICACIONES TÉCNICAS

### INFORMACIÓN DEL USUARIO FINAL
- **Perfil:** DJ profesional con ~25 años de experiencia
- **Equipamiento:** Mesa mezcladora Pioneer de ~8 años (CDJ series)
- **Método actual:** 5 pendrives temáticos organizados mentalmente
- **Conocimiento técnico:** Básico-intermedio, prefiere soluciones simples
- **Helper:** Hijo estudiante con tiempo limitado para mantenimiento

### PROBLEMÁTICA A RESOLVER
```
PROBLEMA PRINCIPAL:
- Música desorganizada con duplicados, archivos corruptos y metadata inconsistente
- Dificultad para encontrar canciones durante eventos (especialmente música actual)
- Navegación lenta en equipos Pioneer durante presentaciones en vivo
- Falta de música actualizada para audiencias jóvenes

RESTRICCIONES:
- Solución debe funcionar con equipos Pioneer existentes
- Interface simple para usuario con conocimientos técnicos limitados  
- Mantenimiento mínimo requerido
- Respeto al sistema mental existente (5 pendrives temáticos)
```

## REQUERIMIENTOS FUNCIONALES

### MÓDULO 1: ESCANEADO Y ANÁLISIS DE ARCHIVOS
```python
# RESPONSABILIDADES:
- Escanear recursivamente directorios buscando archivos de audio
- Soportar formatos: MP3, WAV, FLAC, M4A, AAC
- Extraer metadata completa: título, artista, álbum, género, BPM, año, duración
- Calcular hash MD5 para identificación única de archivos
- Detectar archivos corruptos o no reproducibles
- Generar reporte de archivos encontrados vs. procesables

# FUNCIONALIDADES ESPECÍFICAS:
def scan_directory(path: str) -> List[AudioFile]:
    """Escanea directorio y retorna lista de archivos de audio válidos"""
    
def extract_metadata(file_path: str) -> AudioMetadata:
    """Extrae metadata completa usando Mutagen"""
    
def calculate_file_hash(file_path: str) -> str:
    """Calcula hash MD5 del contenido del archivo"""
    
def validate_audio_integrity(file_path: str) -> bool:
    """Verifica que el archivo de audio no esté corrupto"""
```

### MÓDULO 2: GESTIÓN DE DUPLICADOS
```python
# RESPONSABILIDADES:
- Identificar duplicados exactos (mismo hash MD5)
- Detectar duplicados por metadata (título + artista similar)
- Comparar calidad de audio (bitrate, sample rate)
- Seleccionar automáticamente la mejor versión
- Generar reporte de duplicados eliminados

# ALGORITMO DE DETECCIÓN:
def find_exact_duplicates(files: List[AudioFile]) -> Dict[str, List[AudioFile]]:
    """Agrupa archivos por hash MD5 idéntico"""
    
def find_metadata_duplicates(files: List[AudioFile]) -> List[DuplicateGroup]:
    """Detecta duplicados por similitud de metadata usando Levenshtein distance"""
    
def select_best_version(duplicates: List[AudioFile]) -> AudioFile:
    """Selecciona versión con mejor calidad (bitrate, tamaño, metadata completa)"""
```

### MÓDULO 3: CATEGORIZACIÓN INTELIGENTE
```python
# RESPONSABILIDADES:
- Clasificar por décadas basado en año de lanzamiento y género
- Identificar enganchados/mixes por duración (>6 minutos típicamente)
- Detectar música actual (2020+) y géneros populares jóvenes
- Crear categoría "favoritos" basada en análisis de patrones
- Asignar música a eventos específicos (bodas, cumpleaños, corporativos)

# CATEGORÍAS OBJETIVO:
CATEGORIAS = {
    "decadas_clasicas": {
        "60s": ["rock", "pop", "soul", "motown"],
        "70s": ["disco", "funk", "rock", "pop"],  
        "80s": ["new_wave", "pop", "rock", "dance"],
        "90s": ["grunge", "hip_hop", "pop", "dance"]
    },
    "musica_actual": {
        "reggaeton": ["reggaeton", "latin_trap", "dembow"],
        "pop_actual": ["pop", "electronic_pop", "indie_pop"],
        "urban": ["trap", "hip_hop", "r&b"],
        "cumbia": ["cumbia", "cumbia_villera", "tropical"]
    },
    "eventos_especiales": {
        "bodas": ["romantic", "slow", "classic"],
        "corporativos": ["jazz", "lounge", "background"],
        "fiestas": ["dance", "party", "high_energy"]
    }
}

def categorize_by_decade(file: AudioFile) -> str:
    """Categoriza por década usando año y género"""
    
def detect_mix_tracks(files: List[AudioFile]) -> List[AudioFile]:
    """Identifica enganchados por duración y características del archivo"""
    
def identify_current_music(file: AudioFile) -> bool:
    """Determina si es música actual (2020+) usando año y género"""
```

### MÓDULO 4: OPTIMIZACIÓN PARA PIONEER
```python
# RESPONSABILIDADES:
- Crear estructura de carpetas compatible con navegación Pioneer CDJ
- Normalizar nombres de archivos (sin caracteres especiales)
- Generar jerarquía máximo 3 niveles de profundidad
- Optimizar metadata para display en equipos Pioneer
- Crear archivos de base de datos (.PDB) si es necesario

# ESTRUCTURA PIONEER-OPTIMIZADA:
PIONEER_STRUCTURE = {
    "max_folder_depth": 3,
    "forbidden_chars": ['<', '>', ':', '"', '/', '\\', '|', '?', '*'],
    "max_filename_length": 255,
    "preferred_formats": ["MP3", "WAV"],
    "metadata_fields": ["TITLE", "ARTIST", "BPM", "GENRE", "YEAR"]
}

def create_pioneer_structure(categorized_music: Dict) -> Dict:
    """Genera estructura de carpetas compatible con Pioneer"""
    
def sanitize_filename(filename: str) -> str:
    """Limpia nombre de archivo para compatibilidad Pioneer"""
    
def optimize_metadata_for_pioneer(file: AudioFile) -> AudioFile:
    """Optimiza metadata para display correcto en equipos Pioneer"""
```

### MÓDULO 5: GENERADOR DE PENDRIVES
```python
# RESPONSABILIDADES:
- Distribuir música en 5 pendrives temáticos de máximo 32GB cada uno
- Balancear contenido para evitar sobrecarga de un pendrive
- Mantener coherencia temática en cada pendrive
- Generar reportes de contenido por pendrive
- Crear sistema de backup y sincronización

# DISTRIBUCIÓN DE PENDRIVES:
PENDRIVE_THEMES = {
    "drive_1": {
        "name": "Décadas Clásicas (60s-90s)",
        "content": ["60s", "70s", "80s", "90s"],
        "max_size_gb": 32,
        "priority": "chronological_balance"
    },
    "drive_2": {
        "name": "Enganchados & Mixes", 
        "content": ["mixes", "long_tracks", "mashups"],
        "max_size_gb": 32,
        "priority": "duration_based"
    },
    "drive_3": {
        "name": "Favoritos de Siempre",
        "content": ["high_frequency", "crowd_pleasers", "classics"],
        "max_size_gb": 32, 
        "priority": "popularity_based"
    },
    "drive_4": {
        "name": "Música Actual (2020+)",
        "content": ["reggaeton", "trap", "pop_actual", "cumbia"],
        "max_size_gb": 32,
        "priority": "recency_and_genre"
    },
    "drive_5": {
        "name": "Eventos Especiales",
        "content": ["bodas", "corporativos", "infantiles", "teens"],
        "max_size_gb": 32,
        "priority": "event_type"
    }
}

def distribute_music_by_theme(music_library: Dict) -> Dict[str, PendriveContent]:
    """Distribuye música en 5 pendrives según temas definidos"""
    
def calculate_storage_optimization(pendrive_content: PendriveContent) -> StorageReport:
    """Optimiza distribución para maximizar uso de espacio"""
```

### MÓDULO 6: INTERFAZ DE USUARIO
```python
# RESPONSABILIDADES:
- Dashboard principal con funciones básicas
- Wizard de configuración inicial paso a paso
- Vista previa de organización antes de procesar
- Barras de progreso en tiempo real
- Reportes finales y resúmenes de cambios

# COMPONENTES DE UI:
class MainWindow:
    """Ventana principal de la aplicación"""
    - source_directory_selector()
    - target_drives_selector() 
    - preview_organization()
    - start_processing_button()
    - progress_monitoring()

class ConfigurationWizard:
    """Asistente de configuración inicial"""
    - welcome_screen()
    - source_selection()
    - preferences_setup()
    - target_configuration()
    - confirmation_summary()

class ProgressMonitor:
    """Monitor de progreso con feedback visual"""
    - overall_progress_bar()
    - current_task_indicator()
    - estimated_time_remaining()
    - detailed_log_viewer()
```

### MÓDULO 7: GESTIÓN DE DATOS
```python
# RESPONSABILIDADES:
- Crear base de datos SQLite para catalogar música
- Almacenar metadata, categorías y ubicaciones
- Generar reportes de biblioteca musical
- Mantener historial de cambios
- Exportar datos a CSV/Excel para análisis

# ESQUEMA DE BASE DE DATOS:
DATABASE_SCHEMA = """
CREATE TABLE audio_files (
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
    last_modified TIMESTAMP,
    category TEXT,
    pendrive_assignment TEXT
);

CREATE TABLE duplicates_removed (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    original_path TEXT,
    duplicate_path TEXT, 
    removal_reason TEXT,
    date_removed TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE processing_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    files_processed INTEGER,
    duplicates_found INTEGER,
    files_categorized INTEGER,
    pendrives_generated INTEGER,
    total_processing_time_seconds INTEGER
);
"""
```

## STACK TECNOLÓGICO REQUERIDO

### LENGUAJE Y FRAMEWORKS
```python
# LENGUAJE PRINCIPAL
Python 3.9+

# INTERFAZ GRÁFICA
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import customtkinter as ctk  # Para interface más moderna

# PROCESAMIENTO DE AUDIO
import mutagen  # Para metadata de archivos de audio
from mutagen.mp3 import MP3
from mutagen.flac import FLAC  
from mutagen.mp4 import MP4

# ANÁLISIS DE ARCHIVOS
import hashlib  # Para cálculo de hash MD5
import os, sys, pathlib
import shutil  # Para operaciones de archivos
import glob   # Para búsqueda de archivos

# BASE DE DATOS
import sqlite3
import pandas as pd  # Para reportes y exportación

# UTILIDADES
import threading  # Para operaciones en background
import queue      # Para comunicación entre threads
import time, datetime
import json, csv
import re         # Para limpieza de nombres de archivos
import logging    # Para logs detallados
```

### LIBRERÍAS ESPECÍFICAS
```bash
# INSTALACIÓN DE DEPENDENCIAS
pip install mutagen>=1.45.1
pip install customtkinter>=5.0.0  
pip install pandas>=1.5.0
pip install Pillow>=9.0.0
pip install python-Levenshtein>=0.12.0  # Para detección de duplicados por similitud
```

## ARQUITECTURA DEL CÓDIGO

### ESTRUCTURA DE ARCHIVOS REQUERIDA
```
pioneer_dj_library_manager/
├── main.py                          # Punto de entrada principal
├── config/
│   ├── __init__.py
│   ├── settings.py                  # Configuraciones globales
│   └── constants.py                 # Constantes del sistema
├── modules/
│   ├── __init__.py
│   ├── audio_scanner.py            # Módulo 1
│   ├── duplicate_manager.py        # Módulo 2  
│   ├── music_categorizer.py        # Módulo 3
│   ├── pioneer_optimizer.py        # Módulo 4
│   ├── pendrive_generator.py       # Módulo 5
│   ├── user_interface.py           # Módulo 6
│   └── database_manager.py         # Módulo 7
├── utils/
│   ├── __init__.py
│   ├── file_operations.py          # Utilidades de archivos
│   ├── audio_utils.py              # Utilidades específicas de audio
│   └── logging_config.py           # Configuración de logs
├── data/
│   ├── genres_mapping.json         # Mapeo de géneros
│   ├── decade_rules.json           # Reglas de clasificación por décadas
│   └── pioneer_compatibility.json  # Especificaciones Pioneer
├── tests/
│   ├── __init__.py
│   ├── test_audio_scanner.py
│   ├── test_duplicate_manager.py
│   ├── test_music_categorizer.py
│   └── test_integration.py
├── docs/
│   ├── user_manual.md
│   ├── technical_specs.md
│   └── troubleshooting.md
├── assets/
│   ├── icons/
│   └── images/
├── requirements.txt
├── setup.py
└── README.md
```

## CASOS DE USO ESPECÍFICOS

### FLUJO PRINCIPAL DE EJECUCIÓN
```python
# SECUENCIA DE OPERACIONES ESPERADA:

1. INICIALIZACIÓN:
   - Cargar configuraciones del sistema
   - Inicializar base de datos SQLite
   - Preparar interface de usuario

2. CONFIGURACIÓN INICIAL:
   - Solicitar directorio fuente de música
   - Detectar pendrives conectados
   - Configurar preferencias de usuario

3. PROCESAMIENTO:
   - Escanear archivos de audio (Módulo 1)
   - Identificar y eliminar duplicados (Módulo 2) 
   - Categorizar música automáticamente (Módulo 3)
   - Optimizar para Pioneer (Módulo 4)
   - Distribuir en pendrives (Módulo 5)

4. FINALIZACIÓN:
   - Generar reportes de procesamiento
   - Crear backup de configuración
   - Mostrar resumen final al usuario
```

### CASOS EDGE ESPERADOS
```python
# MANEJO DE ERRORES CRÍTICOS:

ERROR_CASES = {
    "insufficient_storage": "Pendrive sin espacio suficiente",
    "corrupted_files": "Archivos de audio corruptos detectados", 
    "missing_metadata": "Archivos sin información de título/artista",
    "unsupported_format": "Formatos de audio no soportados",
    "permission_denied": "Sin permisos para escribir en pendrive",
    "pioneer_incompatibility": "Archivos no compatibles con Pioneer",
    "database_corruption": "Base de datos corrompida",
    "network_interruption": "Proceso interrumpido por usuario"
}

# CADA CASO DEBE TENER:
- Detección temprana del problema
- Mensaje claro al usuario
- Opciones de recuperación
- Logging detallado para debugging
```

## MÉTRICAS Y LOGGING

### INDICADORES DE RENDIMIENTO
```python
# MÉTRICAS A TRACKEAR:
PERFORMANCE_METRICS = {
    "files_processed_per_second": "Velocidad de procesamiento",
    "duplicate_detection_accuracy": "Precisión en detección de duplicados",
    "categorization_success_rate": "Tasa de éxito en categorización",
    "storage_optimization_ratio": "Eficiencia de uso de espacio",
    "user_interface_response_time": "Tiempo de respuesta de UI",
    "total_processing_time": "Tiempo total de procesamiento",
    "memory_usage_peak": "Uso máximo de memoria",
    "error_rate": "Tasa de errores durante procesamiento"
}
```

### CONFIGURACIÓN DE LOGGING
```python
# SISTEMA DE LOGGING DETALLADO:
import logging

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "detailed": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        }
    },
    "handlers": {
        "file": {
            "level": "DEBUG",
            "class": "logging.FileHandler", 
            "filename": "dj_library_manager.log",
            "formatter": "detailed"
        },
        "console": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            "formatter": "detailed"
        }
    },
    "loggers": {
        "audio_scanner": {"level": "DEBUG", "handlers": ["file", "console"]},
        "duplicate_manager": {"level": "DEBUG", "handlers": ["file", "console"]},
        "music_categorizer": {"level": "DEBUG", "handlers": ["file", "console"]}
    }
}
```

## INSTRUCCIONES ESPECÍFICAS DE IMPLEMENTACIÓN

### PRIORIDADES DE DESARROLLO
1. **CRÍTICO:** Módulos 1 y 2 (Scanner + Duplicates) - Base fundamental
2. **ALTO:** Módulo 6 (UI) - Experiencia de usuario esencial  
3. **ALTO:** Módulo 5 (Pendrives) - Funcionalidad core
4. **MEDIO:** Módulos 3 y 4 (Categorización + Pioneer) - Optimizaciones
5. **BAJO:** Módulo 7 (Database) - Reporting y análisis

### ESTÁNDARES DE CÓDIGO REQUERIDOS
```python
# CONVENCIONES OBLIGATORIAS:

1. DOCSTRINGS: Todas las funciones públicas deben tener docstrings
def process_audio_file(file_path: str) -> AudioFile:
    """
    Procesa un archivo de audio individual.
    
    Args:
        file_path (str): Ruta completa al archivo de audio
        
    Returns:
        AudioFile: Objeto con metadata procesada
        
    Raises:
        AudioProcessingError: Si el archivo no puede ser procesado
    """

2. TYPE HINTS: Usar tipado explícito en todas las funciones

3. ERROR HANDLING: Manejo explícito de excepciones
try:
    result = process_file(path)
except AudioProcessingError as e:
    logger.error(f"Error processing {path}: {e}")
    return None

4. TESTING: Cobertura mínima del 80% en módulos críticos

5. PERFORMANCE: Usar threading para operaciones I/O intensivas
```

### CRITERIOS DE ACEPTACIÓN
```python
# EL CÓDIGO GENERADO DEBE:

ACCEPTANCE_CRITERIA = {
    "functionality": [
        "✅ Escanea y procesa archivos MP3, WAV, FLAC, M4A",
        "✅ Elimina duplicados con 95 porciento de precisión", 
        "✅ Categoriza música automáticamente por década y género",
        "✅ Genera 5 pendrives organizados y funcionales",
        "✅ Interface simple e intuitiva para usuario no-técnico",
        "✅ Compatible con equipos Pioneer CDJ"
    ],
    "performance": [
        "✅ Procesa 1000+ archivos en menos de 10 minutos",
        "✅ Usa menos de 2GB de RAM durante procesamiento",
        "✅ Interface responde en menos de 200ms a interacciones",
        "✅ Maneja interrupciones sin corromper datos"
    ],
    "reliability": [
        "✅ Tasa de error menor al 5%",
        "✅ Recuperación automática de errores menores",
        "✅ Backup automático antes de operaciones críticas",
        "✅ Logging detallado para troubleshooting"
    ],
    "usability": [
        "✅ Wizard de configuración inicial paso a paso",
        "✅ Progreso visual durante procesamiento largo", 
        "✅ Reportes claros y comprensibles",
        "✅ Mensajes de error explicativos y accionables"
    ]
}
```

## ENTREGABLES FINALES ESPERADOS

### APLICACIÓN EJECUTABLE
- Archivo .exe standalone (Windows)
- No requiere instalación de Python
- Incluye todas las dependencias
- Tamaño máximo: 150MB

### DOCUMENTACIÓN DE USUARIO
- Manual paso a paso con capturas de pantalla
- Guía de troubleshooting común
- FAQ sobre compatibilidad Pioneer
- Video tutorial opcional (enlace)

### REPORTES AUTOMÁTICOS
- Resumen de archivos procesados
- Lista de duplicados eliminados
- Distribución de música por pendrive
- Estadísticas de biblioteca musical

---

## INSTRUCCIÓN FINAL PARA EL MODELO DE IA

**Genera código Python completo, funcional y bien documentado que implemente todos los módulos especificados. El código debe ser production-ready, siguiendo las mejores prácticas de desarrollo de software, con manejo robusto de errores, logging detallado, y una interface de usuario intuitiva.**

**Prioriza la funcionalidad core (escaneo, duplicados, UI básica) en la primera implementación, manteniendo la arquitectura modular para futuras extensiones.**

**El código resultante debe ser ejecutable inmediatamente por un desarrollador Python con las dependencias instaladas, y debe resolver completamente el problema del DJ profesional especificado en el contexto.**
