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
        
    def run_full_process(self):
        """
        Ejecuta la secuencia completa de operaciones.
        Este método se ejecuta en un hilo secundario.
        """
        try:
            # 1. Conectar a la DB
            self.db_manager.connect()
            
            # 2. Escanear archivos (Módulo 1)
            self.update_progress(0, 100, "Iniciando escaneo...")
            scan_report = self.audio_scanner.scan_directory(self.source_directory, self.update_progress)
            
            # 3. Gestión de duplicados (Módulo 2)
            all_files = self.db_manager.get_all_valid_files()
            kept_files, removed_files = self.duplicate_manager.manage_duplicates(all_files, self.update_progress)
            
            # (Aquí irían los pasos para los módulos 3, 4 y 5)
            
            # Finalización
            self.update_progress(1, 1, "Proceso completado con éxito.")
            messagebox.showinfo("Finalizado", f"Proceso completado.\n"
                                             f"Archivos procesados: {scan_report['processed']}\n"
                                             f"Duplicados eliminados: {len(removed_files)}\n"
                                             f"Archivos finales en la biblioteca: {len(kept_files)}")

        except Exception as e:
            logger.error(f"Ha ocurrido un error grave durante el proceso: {e}", exc_info=True)
            messagebox.showerror("Error Crítico", f"Ha ocurrido un error: {e}")
        finally:
            self.db_manager.close()
            self.start_button.configure(state="normal")