import customtkinter as ctk
from tkinter import messagebox, filedialog, ttk
import csv
from datetime import datetime
from Controllers.database_controller import DatabaseController


class CalificacionesView(ctk.CTkToplevel):
    """Vista para gestionar y visualizar calificaciones de alumnos"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self._database = DatabaseController()
        self._alumnos = []
        self._indice_actual = 0
        self._configurar_ventana()
        self._crear_interfaz()
        self._cargar_alumnos()
    
    def _configurar_ventana(self):
        """Configura la ventana de calificaciones"""
        self.title("Calificaciones de Alumnos")
        
        # Establecer geometría después de que la ventana se actualice
        def set_geometry():
            width = 1000
            height = 700
            x = (self.winfo_screenwidth() // 2) - (width // 2)
            y = (self.winfo_screenheight() // 2) - (height // 2)
            self.geometry(f'{width}x{height}+{x}+{y}')
        
        self.after(100, set_geometry)
    
    def _crear_interfaz(self):
        """Crea la interfaz de calificaciones"""
        # Frame principal
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        ctk.CTkLabel(
            main_frame,
            text="Calificaciones de Alumnos",
            font=("Arial", 24, "bold")
        ).pack(pady=10)
        
        # Frame para información del alumno y navegación
        info_frame = ctk.CTkFrame(main_frame)
        info_frame.pack(fill='x', padx=10, pady=10)
        
        # Botón anterior
        ctk.CTkButton(
            info_frame,
            text="Anterior",
            command=self._alumno_anterior,
            width=100,
            font=("Arial", 12)
        ).pack(side='left', padx=5)
        
        # Info del alumno (centro)
        self.label_alumno = ctk.CTkLabel(
            info_frame,
            text="Seleccione un alumno",
            font=("Arial", 16, "bold")
        )
        self.label_alumno.pack(side='left', expand=True, padx=20)
        
        # Botón siguiente
        ctk.CTkButton(
            info_frame,
            text="Siguiente",
            command=self._alumno_siguiente,
            width=100,
            font=("Arial", 12)
        ).pack(side='left', padx=5)
        
        # Frame para filtros
        filtros_frame = ctk.CTkFrame(main_frame)
        filtros_frame.pack(fill='x', padx=10, pady=5)
        
        ctk.CTkLabel(
            filtros_frame,
            text="Año Académico:",
            font=("Arial", 12)
        ).pack(side='left', padx=5)
        
        self.var_anio = ctk.StringVar(value=f"{datetime.now().year}-{datetime.now().year + 1}")
        self.combo_anio = ctk.CTkComboBox(
            filtros_frame,
            variable=self.var_anio,
            values=self._obtener_anios_disponibles(),
            width=150,
            command=lambda e: self._actualizar_calificaciones()
        )
        self.combo_anio.pack(side='left', padx=5)
        
        # Botón exportar
        ctk.CTkButton(
            filtros_frame,
            text="Exportar Calificaciones",
            command=self._exportar_calificaciones,
            font=("Arial", 12)
        ).pack(side='right', padx=5)
        
        # Frame para el TreeView (DataGrid)
        tree_frame = ctk.CTkFrame(main_frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Crear TreeView
        columns = ("Asignatura", "1ª Eval", "2ª Eval", "Final", "Extraordinaria")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
        
        # Configurar columnas
        for col in columns:
            self.tree.heading(col, text=col)
            if col == "Asignatura":
                self.tree.column(col, width=300, anchor='w')
            else:
                self.tree.column(col, width=100, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Botón cerrar
        ctk.CTkButton(
            main_frame,
            text="Cerrar",
            command=self.destroy,
            font=("Arial", 14),
            width=150,
            height=40,
            fg_color="gray"
        ).pack(pady=10)
    
    def _obtener_anios_disponibles(self) -> list:
        """Obtiene los años académicos disponibles"""
        anio_actual = datetime.now().year
        return [
            f"{anio_actual - 2}-{anio_actual - 1}",
            f"{anio_actual - 1}-{anio_actual}",
            f"{anio_actual}-{anio_actual + 1}",
            f"{anio_actual + 1}-{anio_actual + 2}"
        ]
    
    def _cargar_alumnos(self):
        """Carga la lista de alumnos"""
        try:
            self._alumnos = self._database.obtener_todos_alumnos()
            if self._alumnos:
                self._indice_actual = 0
                self._mostrar_alumno_actual()
            else:
                messagebox.showinfo("Sin datos", "No hay alumnos registrados")
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar alumnos:\n{str(e)}")
    
    def _mostrar_alumno_actual(self):
        """Muestra la información del alumno actual"""
        if not self._alumnos:
            return
        
        alumno = self._alumnos[self._indice_actual]
        # Estructura: id, nombre, apellidos, dni, fecha_nac, tel, email, dir, activo
        nombre_completo = f"{alumno[1]} {alumno[2]}"
        dni = alumno[3]
        
        self.label_alumno.configure(
            text=f"{nombre_completo} - DNI: {dni} ({self._indice_actual + 1}/{len(self._alumnos)})"
        )
        
        self._actualizar_calificaciones()
    
    def _actualizar_calificaciones(self):
        """Actualiza el grid de calificaciones del alumno actual"""
        # Limpiar TreeView
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not self._alumnos:
            return
        
        try:
            alumno = self._alumnos[self._indice_actual]
            id_alumno = alumno[0]
            anio_academico = self.var_anio.get()
            
            # Obtener matrícula del alumno para el año
            matriculas = self._database.obtener_matriculas_por_alumno(id_alumno)
            matricula_anio = None
            for mat in matriculas:
                if mat[2] == anio_academico:  # mat[2] es anio_academico
                    matricula_anio = mat
                    break
            
            if not matricula_anio:
                self.tree.insert('', 'end', values=("No hay matrícula para este año", "", "", "", ""))
                return
            
            id_matricula = matricula_anio[0]
            
            # Obtener calificaciones
            calificaciones = self._database.obtener_calificaciones_por_matricula(id_matricula)
            
            # Organizar por asignatura
            asignaturas_dict = {}
            for cal in calificaciones:
                # cal: id_calif, id_mat, id_clase, id_conv, nota, obs, conv_nombre, asig_nombre, anio_acad
                asignatura = cal[7]
                convocatoria = cal[6]
                nota = cal[4] if cal[4] is not None else "-"
                
                if asignatura not in asignaturas_dict:
                    asignaturas_dict[asignatura] = {"1ª Evaluación": "-", "2ª Evaluación": "-", 
                                                     "Final": "-", "Extraordinaria": "-"}
                
                asignaturas_dict[asignatura][convocatoria] = str(nota)
            
            # Insertar en TreeView
            if asignaturas_dict:
                for asignatura, notas in sorted(asignaturas_dict.items()):
                    self.tree.insert('', 'end', values=(
                        asignatura,
                        notas.get("1ª Evaluación", "-"),
                        notas.get("2ª Evaluación", "-"),
                        notas.get("Final", "-"),
                        notas.get("Extraordinaria", "-")
                    ))
            else:
                self.tree.insert('', 'end', values=("No hay calificaciones registradas", "", "", "", ""))
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar calificaciones:\n{str(e)}")
    
    def _alumno_anterior(self):
        """Navega al alumno anterior"""
        if self._alumnos and self._indice_actual > 0:
            self._indice_actual -= 1
            self._mostrar_alumno_actual()
    
    def _alumno_siguiente(self):
        """Navega al alumno siguiente"""
        if self._alumnos and self._indice_actual < len(self._alumnos) - 1:
            self._indice_actual += 1
            self._mostrar_alumno_actual()
    
    def _exportar_calificaciones(self):
        """Exporta las calificaciones a un archivo CSV"""
        if not self._alumnos:
            messagebox.showwarning("Sin datos", "No hay alumnos para exportar")
            return
        
        archivo = filedialog.asksaveasfilename(
            title="Guardar calificaciones",
            defaultextension=".csv",
            filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")]
        )
        
        if not archivo:
            return
        
        try:
            anio_academico = self.var_anio.get()
            
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                
                # Encabezado
                writer.writerow([
                    "Año Académico", "Convocatoria", "Apellidos", "Nombre", 
                    "DNI", "Asignatura", "Nota"
                ])
                
                # Obtener todas las matrículas del año
                matriculas = self._database.obtener_matriculas_por_anio(anio_academico)
                
                # Para cada matrícula, obtener calificaciones
                for matricula in matriculas:
                    # mat: id_mat, id_alumno, anio, fecha, activo, nombre, apellidos, dni
                    nombre = matricula[5]
                    apellidos = matricula[6]
                    dni = matricula[7]
                    id_matricula = matricula[0]
                    
                    calificaciones = self._database.obtener_calificaciones_por_matricula(id_matricula)
                    
                    for cal in calificaciones:
                        # cal: id_calif, id_mat, id_clase, id_conv, nota, obs, conv_nombre, asig_nombre, anio
                        convocatoria = cal[6]
                        asignatura = cal[7]
                        nota = cal[4] if cal[4] is not None else "Sin calificar"
                        
                        writer.writerow([
                            anio_academico, convocatoria, apellidos, nombre,
                            dni, asignatura, nota
                        ])
            
            messagebox.showinfo("Éxito", f"Calificaciones exportadas correctamente a:\n{archivo}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar calificaciones:\n{str(e)}")
