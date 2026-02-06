import customtkinter as ctk
from tkinter import messagebox
from Views.inscripcion_view import InscripcionView
from Views.calificaciones_view import CalificacionesView
from Views.gestion_view import GestionView
from Controllers.database_controller import DatabaseController


class MenuPrincipalView(ctk.CTkToplevel):
    """Vista del menú principal de la aplicación"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self._parent = parent
        self._database = DatabaseController()
        self._configurar_ventana()
        self._crear_interfaz()
    
    def _configurar_ventana(self):
        """Configura la ventana del menú principal"""
        self.title("Instituto DGP - Menú Principal")
        
        # Establecer geometría después de que la ventana se actualice
        def set_geometry():
            width = 900
            height = 700
            x = (self.winfo_screenwidth() // 2) - (width // 2)
            y = (self.winfo_screenheight() // 2) - (height // 2)
            self.geometry(f'{width}x{height}+{x}+{y}')
        
        self.after(100, set_geometry)
        
        # Al cerrar el menú, cerrar toda la aplicación
        self.protocol("WM_DELETE_WINDOW", self._cerrar_aplicacion)
    
    def _crear_interfaz(self):
        """Crea la interfaz del menú principal"""
        # Frame principal con padding
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        ctk.CTkLabel(
            main_frame, 
            text="Sistema de Gestión del Instituto",
            font=("Arial", 28, "bold")
        ).pack(pady=20)
        
        ctk.CTkLabel(
            main_frame,
            text="Seleccione una opción:",
            font=("Arial", 16)
        ).pack(pady=10)
        
        # Frame para los botones del menú
        botones_frame = ctk.CTkFrame(main_frame)
        botones_frame.pack(pady=20, padx=40, fill='both', expand=True)
        
        # Configurar grid
        botones_frame.grid_columnconfigure(0, weight=1)
        botones_frame.grid_columnconfigure(1, weight=1)
        
        # Botones del menú (organizados en 2 columnas)
        botones = [
            ("Inscripción de Alumnos", self._abrir_inscripcion, 0, 0),
            ("Gestión de Alumnos", lambda: self._abrir_gestion("alumnos"), 0, 1),
            ("Gestión de Profesores", lambda: self._abrir_gestion("profesores"), 1, 0),
            ("Gestión de Dirección", lambda: self._abrir_gestion("direccion"), 1, 1),
            ("Gestión de Aulas", lambda: self._abrir_gestion("aulas"), 2, 0),
            ("Gestión de Asignaturas", lambda: self._abrir_gestion("asignaturas"), 2, 1),
            ("Gestión de Clases", lambda: self._abrir_gestion("clases"), 3, 0),
            ("Gestión de Matrículas", lambda: self._abrir_gestion("matriculas"), 3, 1),
            ("Calificaciones", self._abrir_calificaciones, 4, 0),
            ("Gestión de Materiales", lambda: self._abrir_gestion("materiales"), 4, 1),
            ("Importar Materiales", self._importar_materiales, 5, 0),
            ("Gestión de Convocatorias", lambda: self._abrir_gestion("convocatorias"), 5, 1),
        ]
        
        for texto, comando, fila, columna in botones:
            btn = ctk.CTkButton(
                botones_frame,
                text=texto,
                command=comando,
                font=("Arial", 14),
                height=50,
                corner_radius=10
            )
            btn.grid(row=fila, column=columna, padx=10, pady=10, sticky="ew")
        
        # Botón de cerrar
        ctk.CTkButton(
            main_frame,
            text="Cerrar Aplicación",
            command=self._cerrar_aplicacion,
            font=("Arial", 14),
            fg_color="red",
            hover_color="darkred",
            height=50
        ).pack(pady=20, padx=40, fill='x')
    
    def _abrir_inscripcion(self):
        """Abre la ventana de inscripción"""
        InscripcionView(self)
    
    def _abrir_calificaciones(self):
        """Abre la ventana de calificaciones"""
        CalificacionesView(self)
    
    def _abrir_gestion(self, tipo):
        """Abre la ventana de gestión según el tipo"""
        GestionView(self, tipo)
    
    def _importar_materiales(self):
        """Importa materiales desde un archivo"""
        from tkinter import filedialog
        
        archivo = filedialog.askopenfilename(
            title="Seleccionar archivo de materiales",
            filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")]
        )
        
        if archivo:
            try:
                importados, errores = self._database.importar_materiales_desde_archivo(archivo)
                
                mensaje = f"Importados: {importados} materiales"
                if errores:
                    mensaje += f"\n\nErrores encontrados:\n" + "\n".join(errores[:10])
                    if len(errores) > 10:
                        mensaje += f"\n... y {len(errores) - 10} errores más"
                
                messagebox.showinfo("Importación completada", mensaje)
            except Exception as e:
                messagebox.showerror("Error", f"Error al importar materiales:\n{str(e)}")
    
    def _cerrar_aplicacion(self):
        """Cierra toda la aplicación"""
        if messagebox.askyesno("Confirmar", "¿Está seguro que desea cerrar la aplicación?"):
            self._parent.quit()
