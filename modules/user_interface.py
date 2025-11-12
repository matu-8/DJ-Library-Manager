# modules/user_interface.py
"""
Módulo 6: Interfaz Gráfica de Usuario con CustomTkinter.
"""
import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
import logging

from modules.database_manager import DatabaseManager
from modules.audio_scanner import AudioScanner
from modules.duplicate_manager import DuplicateManager
# Importar los otros módulos cuando estén listos

logger = logging.getLogger(__name__)

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Pioneer-Ready DJ Library Manager")
        self.geometry("800x600")
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.source_directory = ""
        self.target_drives = []

        # --- Componentes de la UI ---
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(padx=20, pady=20, fill="both", expand=True)

        self.title_label = ctk.CTkLabel(self.main_frame, text="Gestor de Biblioteca para DJ", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.pack(pady=10)

        # Selección de directorio
        self.source_button = ctk.CTkButton(self.main_frame, text="1. Seleccionar Carpeta de Música", command=self.select_source_directory)
        self.source_button.pack(pady=10)
        self.source_label = ctk.CTkLabel(self.main_frame, text="Ninguna carpeta seleccionada")
        self.source_label.pack()

        # Botón de inicio
        self.start_button = ctk.CTkButton(self.main_frame, text="Iniciar Proceso", command=self.start_processing_thread, state="disabled")
        self.start_button.pack(pady=20)
        
        # Progreso y logs
        self.progress_bar = ctk.CTkProgressBar(self.main_frame)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=10, fill="x", padx=20)

        self.status_label = ctk.CTkLabel(self.main_frame, text="Listo para iniciar.")
        self.status_label.pack()

        # --- Lógica de la aplicación ---
        self.db_manager = DatabaseManager()
        self.audio_scanner = AudioScanner(self.db_manager)
        self.duplicate_manager = DuplicateManager()

    def select_source_directory(self):
        directory = filedialog.askdirectory(title="Selecciona tu carpeta de música")
        if directory:
            self.source_directory = directory
            self.source_label.configure(text=f"Carpeta: {directory}")
            self.start_button.configure(state="normal")
            logger.info(f"Directorio fuente seleccionado: {self.source_directory}")

    def update_progress(self, current, total, message):
        """Función para ser llamada desde otros hilos para actualizar la UI."""
        progress_value = current / total if total > 0 else 0
        self.progress_bar.set(progress_value)
        self.status_label.configure(text=f"({current}/{total}) {message}")
        self.update_idletasks() # Forzar actualización de la UI

    def start_processing_thread(self):
        """Inicia el proceso en un hilo separado para no bloquear la UI."""
        if not self.source_directory:
            messagebox.showerror("Error", "Debes seleccionar una carpeta de música primero.")
            return
        
        self.start_button.configure(state="disabled")
        processing_thread = threading.Thread(target=self.run_full_process)
        processing_thread.start()
        
    # EN: modules/user_interface.py
# REEMPLAZA LA FUNCIÓN run_full_process ENTERA CON ESTO:

    def run_full_process(self):
        """
        Ejecuta la secuencia completa de operaciones de forma segura y lógica.
        """
        try:
            self.db_manager.connect()

            # 1. Cargar la biblioteca existente ANTES de escanear.
            self.update_progress(0, 100, "Cargando biblioteca existente...")
            existing_files = self.db_manager.get_all_valid_files()
            logger.info(f"Se cargaron {len(existing_files)} archivos de la base de datos.")

            # 2. Escanear la nueva carpeta para obtener solo los archivos nuevos.
            # Esta función ahora solo procesará y devolverá los archivos, sin guardarlos en la DB aún.
            newly_scanned_files = self.audio_scanner.scan_and_process_directory(self.source_directory, self.update_progress)
            
            if not newly_scanned_files:
                messagebox.showinfo("Información", "No se encontraron nuevos archivos de audio válidos en la carpeta seleccionada.")
                self.start_button.configure(state="normal")
                self.db_manager.close()
                return

            # 3. GESTIÓN DE DUPLICADOS EN PASOS LÓGICOS
            self.update_progress(50, 100, "Buscando duplicados...")

            # Paso 3a: Encontrar duplicados DENTRO del nuevo lote.
            new_unique_files, duplicates_in_new_batch = self.duplicate_manager.manage_duplicates(newly_scanned_files)
            
            # Paso 3b: Comparar los nuevos archivos únicos contra la biblioteca existente.
            truly_new_files = []
            duplicates_vs_existing = []
            
            for new_file in new_unique_files:
                is_duplicate = False
                for existing_file in existing_files:
                    # Comprobación por hash (exacto)
                    if new_file['file_hash'] and new_file['file_hash'] == existing_file['file_hash']:
                        is_duplicate = True
                        break
                
                if not is_duplicate:
                    truly_new_files.append(new_file)
                else:
                    duplicates_vs_existing.append(new_file)
            
            total_duplicates_found = len(duplicates_in_new_batch) + len(duplicates_vs_existing)

            # 4. Guardar solo los archivos genuinamente nuevos en la base de datos.
            self.update_progress(80, 100, "Guardando nuevos archivos en la biblioteca...")
            for file_data in truly_new_files:
                self.db_manager.insert_audio_file(file_data)
            
            # (Aquí irían los pasos para los módulos 3, 4 y 5, operando sobre `truly_new_files`)

            # 5. Finalización con un reporte CORRECTO Y LÓGICO.
            final_library_size = len(existing_files) + len(truly_new_files)
            self.update_progress(100, 100, "Proceso completado con éxito.")
            
            summary_message = (f"Proceso completado para la carpeta seleccionada.\n\n"
                               f"Archivos nuevos procesados: {len(newly_scanned_files)}\n"
                               f"Duplicados encontrados en esta sesión: {total_duplicates_found}\n"
                               f"Archivos nuevos añadidos a la biblioteca: {len(truly_new_files)}\n\n"
                               f"Archivos totales en la biblioteca ahora: {final_library_size}")
            messagebox.showinfo("Finalizado", summary_message)

        except Exception as e:
            logger.error(f"Ha ocurrido un error grave durante el proceso: {e}", exc_info=True)
            messagebox.showerror("Error Crítico", f"Ha ocurrido un error: {e}")
        finally:
            self.db_manager.close()
            self.start_button.configure(state="normal")