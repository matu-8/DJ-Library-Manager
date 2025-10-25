# modules/duplicate_manager.py
"""
Módulo 2: Gestión de Archivos Duplicados.
"""
import os
import logging
from collections import defaultdict
from typing import List, Dict, Any, Tuple
from thefuzz import fuzz

from config.settings import METADATA_SIMILARITY_THRESHOLD

logger = logging.getLogger(__name__)

class DuplicateManager:

    def find_exact_duplicates(self, files: List[Dict[str, Any]]) -> Dict[str, List[Dict]]:
        """
        Encuentra duplicados exactos agrupando archivos por su hash MD5.

        Args:
            files (List[Dict[str, Any]]): Lista de diccionarios de archivos.

        Returns:
            Dict[str, List[Dict]]: Diccionario donde las claves son hashes y los valores son listas de archivos duplicados.
        """
        hashes = defaultdict(list)
        for file_info in files:
            if file_info['file_hash'] != "N/A":
                hashes[file_info['file_hash']].append(file_info)
        
        return {h: file_list for h, file_list in hashes.items() if len(file_list) > 1}

    def find_metadata_duplicates(self, files: List[Dict[str, Any]]) -> List[List[Dict]]:
        """
        Encuentra duplicados por similitud de metadata (título + artista).

        Args:
            files (List[Dict[str, Any]]): Lista de diccionarios de archivos.

        Returns:
            List[List[Dict]]: Una lista de grupos, donde cada grupo es una lista de archivos duplicados por metadata.
        """
        # Normalizar y crear una clave de metadata para cada archivo
        for file in files:
            title = file.get('title', '').lower().strip()
            artist = file.get('artist', '').lower().strip()
            file['_normalized_key'] = f"{title} - {artist}"
        
        groups = []
        processed_indices = set()

        for i in range(len(files)):
            if i in processed_indices:
                continue
            
            current_group = [files[i]]
            processed_indices.add(i)
            
            for j in range(i + 1, len(files)):
                if j in processed_indices:
                    continue
                similarity = fuzz.ratio(files[i]['_normalized_key'], files[j]['_normalized_key']) / 100.0
                if similarity >= METADATA_SIMILARITY_THRESHOLD:
                    current_group.append(files[j])
                    processed_indices.add(j)
            
            if len(current_group) > 1:
                groups.append(current_group)

        return groups

    def select_best_version(self, duplicates: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Selecciona la mejor versión de un grupo de archivos duplicados.
        Criterios: Mayor bitrate, luego mayor tamaño de archivo, luego metadata más completa.
        """
        
        def quality_score(file_info):
            # Prioridad 1: Bitrate
            bitrate = file_info.get('bitrate', 0) or 0
            # Prioridad 2: Tamaño de archivo
            size = file_info.get('file_size_bytes', 0) or 0
            # Prioridad 3: Metadata (evitar 'Desconocido')
            metadata_completeness = sum(1 for key in ['title', 'artist', 'album', 'year'] if file_info.get(key) not in [None, 'Desconocido'])
            return (bitrate, size, metadata_completeness)

        return max(duplicates, key=quality_score)
        
    def manage_duplicates(self, all_files: List[Dict[str, Any]], progress_callback=None) -> Tuple[List[Dict], List[Dict]]:
        """
        Proceso completo para encontrar, seleccionar el mejor y eliminar duplicados.

        Args:
            all_files (List[Dict[str, Any]]): Todos los archivos de la biblioteca.
            progress_callback: Función para reportar progreso.

        Returns:
            Tuple[List[Dict], List[Dict]]: (Archivos a mantener, Archivos eliminados)
        """
        to_keep = []
        to_remove = []

        # 1. Duplicados exactos (por hash)
        if progress_callback: progress_callback(0, 100, "Buscando duplicados exactos...")
        exact_duplicates = self.find_exact_duplicates(all_files)
        hashes_processed = set()
        
        for h, files in exact_duplicates.items():
            best = self.select_best_version(files)
            to_keep.append(best)
            for f in files:
                if f['file_path'] != best['file_path']:
                    to_remove.append(f)
            hashes_processed.add(h)

        # 2. Archivos que no son duplicados exactos
        remaining_files = [f for f in all_files if f['file_hash'] not in hashes_processed]

        # 3. Duplicados por metadata
        if progress_callback: progress_callback(50, 100, "Buscando duplicados por metadata...")
        metadata_groups = self.find_metadata_duplicates(remaining_files)
        paths_in_metadata_groups = set()

        for group in metadata_groups:
            best = self.select_best_version(group)
            to_keep.append(best)
            for f in group:
                paths_in_metadata_groups.add(f['file_path'])
                if f['file_path'] != best['file_path']:
                    to_remove.append(f)
        
        # 4. Archivos únicos restantes
        final_unique_files = [f for f in remaining_files if f['file_path'] not in paths_in_metadata_groups]
        to_keep.extend(final_unique_files)
        
        if progress_callback: progress_callback(100, 100, "Gestión de duplicados completada.")
        
        # Opcional: eliminar físicamente los archivos
        # for f in to_remove:
        #     try:
        #         os.remove(f['file_path'])
        #         logger.info(f"Archivo duplicado eliminado: {f['file_path']}")
        #     except OSError as e:
        #         logger.error(f"No se pudo eliminar el archivo duplicado {f['file_path']}: {e}")

        return to_keep, to_remove