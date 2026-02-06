import customtkinter as ctk
from tkinter import messagebox, ttk
from datetime import datetime

from Controllers.database_controller import DatabaseController
from Models.alumno_modelo import Alumno
from Models.profesor_modelo import Profesor
from Models.direccion_modelo import Direccion
from Models.aula_modelo import Aula
from Models.asignatura_modelo import Asignatura
from Models.material_modelo import Material
from Models.clase_modelo import Clase
from Models.matricula_modelo import Matricula
from Models.convocatoria_modelo import Convocatoria


class GestionView(ctk.CTkToplevel):
    """Vista genérica para gestión CRUD de entidades"""
    
    def __init__(self, parent, tipo):
        super().__init__(parent)
        self._database = DatabaseController()
        self._tipo = tipo
        self._registro_actual = None
        
        # Configuraciones específicas por tipo
        self._configuraciones = {
            "alumnos": {
                "titulo": "Gestión de Alumnos",
                "columnas": ("ID", "Nombre", "Apellidos", "DNI", "Email", "Teléfono"),
                "ancho_columnas": (50, 150, 150, 100, 200, 100)
            },
            "profesores": {
                "titulo": "Gestión de Profesores",
                "columnas": ("ID", "Nombre", "Apellidos", "DNI", "Email", "Especialidad"),
                "ancho_columnas": (50, 150, 150, 100, 200, 150)
            },
            "direccion": {
                "titulo": "Gestión de Dirección",
                "columnas": ("ID", "Cargo", "Nombre Profesor", "Apellidos", "Fecha Inicio"),
                "ancho_columnas": (50, 150, 200, 150, 120)
            },
            "aulas": {
                "titulo": "Gestión de Aulas",
                "columnas": ("ID", "Número", "Capacidad", "Tipo", "Equipamiento"),
                "ancho_columnas": (50, 100, 100, 150, 300)
            },
            "asignaturas": {
                "titulo": "Gestión de Asignaturas",
                "columnas": ("ID", "Nombre", "Departamento", "Curso", "Horas Semanales"),
                "ancho_columnas": (50, 250, 200, 100, 120)
            },
            "materiales": {
                "titulo": "Gestión de Materiales",
                "columnas": ("ID", "Nombre", "Cantidad", "Aula", "Estado"),
                "ancho_columnas": (50, 250, 100, 100, 120)
            },
            "clases": {
                "titulo": "Gestión de Clases",
                "columnas": ("ID", "Asignatura", "Profesor", "Aula", "Año Académico"),
                "ancho_columnas": (50, 200, 200, 100, 120)
            },
            "matriculas": {
                "titulo": "Gestión de Matrículas",
                "columnas": ("ID", "Alumno", "DNI", "Año Académico", "Fecha Matrícula"),
                "ancho_columnas": (50, 250, 100, 120, 120)
            },
            "convocatorias": {
                "titulo": "Gestión de Convocatorias",
                "columnas": ("ID", "Nombre", "Año Académico", "Fecha Inicio", "Fecha Fin"),
                "ancho_columnas": (50, 200, 120, 120, 120)
            }
        }
        
        self._configurar_ventana()
        self._crear_interfaz()
        self._cargar_datos()
    
    def _configurar_ventana(self):
        """Configura la ventana"""
        config = self._configuraciones[self._tipo]
        self.title(config["titulo"])
        
        # Establecer geometría después de que la ventana se actualice
        def set_geometry():
            width = 1100
            height = 700
            x = (self.winfo_screenwidth() // 2) - (width // 2)
            y = (self.winfo_screenheight() // 2) - (height // 2)
            self.geometry(f'{width}x{height}+{x}+{y}')
        
        self.after(100, set_geometry)
    
    def _crear_interfaz(self):
        """Crea la interfaz"""
        config = self._configuraciones[self._tipo]
        
        # Frame principal
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        ctk.CTkLabel(
            main_frame,
            text=config["titulo"],
            font=("Arial", 24, "bold")
        ).pack(pady=10)
        
        # Frame para botones de acción
        botones_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        botones_frame.pack(fill='x', pady=10)
        
        ctk.CTkButton(
            botones_frame,
            text="Nuevo",
            command=self._nuevo_registro,
            font=("Arial", 12),
            width=120,
            fg_color="green",
            hover_color="darkgreen"
        ).pack(side='left', padx=5)
        
        ctk.CTkButton(
            botones_frame,
            text="Editar",
            command=self._editar_registro,
            font=("Arial", 12),
            width=120
        ).pack(side='left', padx=5)
        
        ctk.CTkButton(
            botones_frame,
            text="Eliminar",
            command=self._eliminar_registro,
            font=("Arial", 12),
            width=120,
            fg_color="red",
            hover_color="darkred"
        ).pack(side='left', padx=5)
        
        ctk.CTkButton(
            botones_frame,
            text="Actualizar",
            command=self._cargar_datos,
            font=("Arial", 12),
            width=120
        ).pack(side='left', padx=5)
        
        # Frame para TreeView
        tree_frame = ctk.CTkFrame(main_frame)
        tree_frame.pack(fill='both', expand=True, pady=10)
        
        # Crear TreeView
        self.tree = ttk.Treeview(
            tree_frame, 
            columns=config["columnas"], 
            show='headings', 
            height=20
        )
        
        # Configurar columnas
        for idx, col in enumerate(config["columnas"]):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=config["ancho_columnas"][idx])
        
        # Scrollbars
        scrollbar_y = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree.yview)
        scrollbar_x = ttk.Scrollbar(tree_frame, orient='horizontal', command=self.tree.xview)
        self.tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        self.tree.grid(row=0, column=0, sticky='nsew')
        scrollbar_y.grid(row=0, column=1, sticky='ns')
        scrollbar_x.grid(row=1, column=0, sticky='ew')
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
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
    
    def _cargar_datos(self):
        """Carga los datos en el TreeView"""
        # Limpiar TreeView
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            datos = self._obtener_datos_segun_tipo()
            
            for registro in datos:
                valores = self._formatear_registro(registro)
                self.tree.insert('', 'end', values=valores)
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar datos:\n{str(e)}")
    
    def _obtener_datos_segun_tipo(self):
        """Obtiene los datos según el tipo de entidad"""
        if self._tipo == "alumnos":
            return self._database.obtener_todos_alumnos()
        elif self._tipo == "profesores":
            return self._database.obtener_todos_profesores()
        elif self._tipo == "direccion":
            return self._database.obtener_toda_direccion()
        elif self._tipo == "aulas":
            return self._database.obtener_todas_aulas()
        elif self._tipo == "asignaturas":
            return self._database.obtener_todas_asignaturas()
        elif self._tipo == "materiales":
            return self._database.obtener_todos_materiales()
        elif self._tipo == "clases":
            return self._database.obtener_todas_clases()
        elif self._tipo == "matriculas":
            return self._database.obtener_todas_matriculas()
        elif self._tipo == "convocatorias":
            return self._database.obtener_todas_convocatorias()
        return []
    
    def _formatear_registro(self, registro):
        """Formatea un registro para mostrarlo en el TreeView"""
        if self._tipo == "alumnos":
            # Estructura: id_alumno, nombre, apellidos, dni, fecha_nacimiento, telefono, email, direccion, activo
            # Índices:    0,         1,      2,         3,    4,                5,        6,     7,         8
            # Columnas mostradas: ID, Nombre, Apellidos, DNI, Email, Teléfono
            return (registro[0], registro[1], registro[2], registro[3], registro[6], registro[5])
        elif self._tipo == "profesores":
            # id, nombre, apellidos, dni, tel, email, especialidad, activo
            return (registro[0], registro[1], registro[2], registro[3], registro[5], registro[6])
        elif self._tipo == "direccion":
            # id, id_prof, cargo, fecha_ini, fecha_fin, activo, nombre, apellidos
            return (registro[0], registro[2], registro[6], registro[7], registro[3])
        elif self._tipo == "aulas":
            # id, numero, capacidad, tipo, equipamiento, activo
            return (registro[0], registro[1], registro[2], registro[3], registro[4])
        elif self._tipo == "asignaturas":
            # id, nombre, depto, curso, horas, activo
            return (registro[0], registro[1], registro[2], registro[3], registro[4])
        elif self._tipo == "materiales":
            # id, nombre, desc, cantidad, id_aula, estado, aula_numero
            aula = registro[6] if len(registro) > 6 and registro[6] else "Sin asignar"
            return (registro[0], registro[1], registro[3], aula, registro[5])
        elif self._tipo == "clases":
            # id, id_prof, id_aula, id_asig, anio, horario, prof_nom, prof_ape, aula_num, asig_nom
            return (registro[0], registro[9], f"{registro[6]} {registro[7]}", registro[8], registro[4])
        elif self._tipo == "matriculas":
            # id, id_alumno, anio, fecha, activo, nombre, apellidos, dni
            return (registro[0], f"{registro[5]} {registro[6]}", registro[7], registro[2], registro[3])
        elif self._tipo == "convocatorias":
            # id, nombre, anio, fecha_ini, fecha_fin
            return (registro[0], registro[1], registro[2], registro[3], registro[4])
        return registro
    
    def _nuevo_registro(self):
        """Abre formulario para nuevo registro"""
        FormularioDialog(self, self._tipo, None, self._cargar_datos)
    
    def _editar_registro(self):
        """Abre formulario para editar registro seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Selección requerida", "Por favor, seleccione un registro para editar")
            return
        
        # Obtener ID del registro seleccionado
        valores = self.tree.item(seleccion[0])['values']
        id_registro = valores[0]
        
        FormularioDialog(self, self._tipo, id_registro, self._cargar_datos)
    
    def _eliminar_registro(self):
        """Elimina el registro seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Selección requerida", "Por favor, seleccione un registro para eliminar")
            return
        
        if not messagebox.askyesno("Confirmar", "¿Está seguro de que desea eliminar este registro?"):
            return
        
        try:
            # Obtener ID del registro seleccionado
            valores = self.tree.item(seleccion[0])['values']
            id_registro = valores[0]
            
            # Eliminar según tipo
            if self._tipo == "alumnos":
                self._database.eliminar_alumno(id_registro)
            elif self._tipo == "profesores":
                self._database.eliminar_profesor(id_registro)
            elif self._tipo == "direccion":
                self._database.eliminar_direccion(id_registro)
            elif self._tipo == "aulas":
                self._database.eliminar_aula(id_registro)
            elif self._tipo == "asignaturas":
                self._database.eliminar_asignatura(id_registro)
            elif self._tipo == "materiales":
                self._database.eliminar_material(id_registro)
            elif self._tipo == "clases":
                self._database.eliminar_clase(id_registro)
            elif self._tipo == "matriculas":
                self._database.eliminar_matricula(id_registro)
            elif self._tipo == "convocatorias":
                self._database.eliminar_convocatoria(id_registro)
            
            messagebox.showinfo("Éxito", "Registro eliminado correctamente")
            self._cargar_datos()
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al eliminar registro:\n{str(e)}")


class FormularioDialog(ctk.CTkToplevel):
    """Diálogo genérico para formularios de edición/creación"""
    
    def __init__(self, parent, tipo, id_registro, callback_actualizar):
        super().__init__(parent)
        self._database = DatabaseController()
        self._tipo = tipo
        self._id_registro = id_registro
        self._callback = callback_actualizar
        self._campos = {}
        
        self.title(f"{'Editar' if id_registro else 'Nuevo'} {tipo.capitalize()}")
        self.geometry("600x700")
        
        self._crear_formulario()
        
        if id_registro:
            self._cargar_datos()
        
        # Modal
        self.grab_set()
        self.focus()
    
    def _crear_formulario(self):
        """Crea el formulario según el tipo"""
        main_frame = ctk.CTkScrollableFrame(self)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        ctk.CTkLabel(
            main_frame,
            text=f"{'Editar' if self._id_registro else 'Nuevo'} {self._tipo.capitalize()}",
            font=("Arial", 20, "bold")
        ).pack(pady=10)
        
        # Frame para campos
        form_frame = ctk.CTkFrame(main_frame)
        form_frame.pack(fill='both', expand=True, pady=10)
        
        # Crear campos según tipo
        campos_config = self._obtener_configuracion_campos()
        
        row = 0
        for campo, config in campos_config.items():
            # Label
            ctk.CTkLabel(
                form_frame,
                text=config["label"],
                font=("Arial", 12)
            ).grid(row=row, column=0, sticky='w', padx=10, pady=8)
            
            # Widget según tipo
            if config.get("tipo") == "combobox":
                var = ctk.StringVar()
                widget = ctk.CTkComboBox(
                    form_frame,
                    variable=var,
                    values=config.get("valores", []),
                    width=300
                )
            elif config.get("tipo") == "textbox":
                widget = ctk.CTkTextbox(form_frame, width=300, height=80)
                var = None
            else:
                var = ctk.StringVar()
                widget = ctk.CTkEntry(form_frame, textvariable=var, width=300)
            
            widget.grid(row=row, column=1, padx=10, pady=8, sticky='ew')
            self._campos[campo] = {"widget": widget, "var": var, "config": config}
            row += 1
        
        # Botones
        botones_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        botones_frame.pack(pady=20)
        
        ctk.CTkButton(
            botones_frame,
            text="Guardar",
            command=self._guardar,
            font=("Arial", 13, "bold"),
            width=150,
            fg_color="green",
            hover_color="darkgreen"
        ).pack(side='left', padx=10)
        
        ctk.CTkButton(
            botones_frame,
            text="Cancelar",
            command=self.destroy,
            font=("Arial", 13),
            width=150,
            fg_color="gray"
        ).pack(side='left', padx=10)
    
    def _obtener_configuracion_campos(self):
        """Retorna la configuración de campos según el tipo"""
        
        if self._tipo == "alumnos":
            return {
                "nombre": {"label": "* Nombre:", "requerido": True},
                "apellidos": {"label": "* Apellidos:", "requerido": True},
                "dni": {"label": "* DNI:", "requerido": True},
                "fecha_nacimiento": {"label": "Fecha Nacimiento (AAAA-MM-DD):"},
                "telefono": {"label": "Teléfono:"},
                "email": {"label": "Email:"},
                "direccion": {"label": "Dirección:", "tipo": "textbox"},
            }
        elif self._tipo == "profesores":
            return {
                "nombre": {"label": "* Nombre:", "requerido": True},
                "apellidos": {"label": "* Apellidos:", "requerido": True},
                "dni": {"label": "* DNI:", "requerido": True},
                "telefono": {"label": "Teléfono:"},
                "email": {"label": "Email:"},
                "especialidad": {"label": "Especialidad:"},
            }
        elif self._tipo == "direccion":
            # Obtener lista de profesores para el combobox
            profesores = self._database.obtener_todos_profesores()
            profesores_lista = [f"{p[0]} - {p[1]} {p[2]}" for p in profesores]
            return {
                "id_profesor": {"label": "* Profesor:", "requerido": True, "tipo": "combobox", "valores": profesores_lista},
                "cargo": {"label": "* Cargo:", "requerido": True, "tipo": "combobox", "valores": ["Director", "Jefe de Estudios", "Secretario"]},
                "fecha_inicio": {"label": "* Fecha Inicio (AAAA-MM-DD):", "requerido": True},
                "fecha_fin": {"label": "Fecha Fin (AAAA-MM-DD):"},
            }
        elif self._tipo == "aulas":
            return {
                "numero": {"label": "* Número de Aula:", "requerido": True},
                "capacidad": {"label": "* Capacidad:", "requerido": True},
                "tipo": {"label": "Tipo:", "tipo": "combobox", "valores": ["Estándar", "Laboratorio", "Informática", "Taller", "Gimnasio", "Biblioteca"]},
                "equipamiento": {"label": "Equipamiento:", "tipo": "textbox"},
            }
        elif self._tipo == "asignaturas":
            return {
                "nombre": {"label": "* Nombre:", "requerido": True},
                "departamento": {"label": "* Departamento:", "requerido": True},
                "curso": {"label": "Curso:", "tipo": "combobox", "valores": ["1º ESO", "2º ESO", "3º ESO", "4º ESO", "1º BACH", "2º BACH"]},
                "horas_semanales": {"label": "Horas Semanales:"},
            }
        elif self._tipo == "materiales":
            # Obtener lista de aulas
            aulas = self._database.obtener_todas_aulas()
            aulas_lista = ["Sin asignar"] + [f"{a[0]} - Aula {a[1]}" for a in aulas]
            return {
                "nombre": {"label": "* Nombre:", "requerido": True},
                "descripcion": {"label": "Descripción:", "tipo": "textbox"},
                "cantidad": {"label": "* Cantidad:", "requerido": True},
                "id_aula": {"label": "Aula:", "tipo": "combobox", "valores": aulas_lista},
                "estado": {"label": "* Estado:", "requerido": True, "tipo": "combobox", "valores": ["Bueno", "Regular", "Malo", "En reparación"]},
            }
        elif self._tipo == "clases":
            # Obtener listas para los combobox
            profesores = self._database.obtener_todos_profesores()
            aulas = self._database.obtener_todas_aulas()
            asignaturas = self._database.obtener_todas_asignaturas()
            
            profesores_lista = [f"{p[0]} - {p[1]} {p[2]}" for p in profesores]
            aulas_lista = [f"{a[0]} - Aula {a[1]}" for a in aulas]
            asignaturas_lista = [f"{a[0]} - {a[1]}" for a in asignaturas]
            
            anio_actual = datetime.now().year
            anios_lista = [
                f"{anio_actual - 1}-{anio_actual}",
                f"{anio_actual}-{anio_actual + 1}",
                f"{anio_actual + 1}-{anio_actual + 2}"
            ]
            
            return {
                "id_profesor": {"label": "* Profesor:", "requerido": True, "tipo": "combobox", "valores": profesores_lista},
                "id_aula": {"label": "* Aula:", "requerido": True, "tipo": "combobox", "valores": aulas_lista},
                "id_asignatura": {"label": "* Asignatura:", "requerido": True, "tipo": "combobox", "valores": asignaturas_lista},
                "anio_academico": {"label": "* Año Académico:", "requerido": True, "tipo": "combobox", "valores": anios_lista},
                "horario": {"label": "Horario:", "tipo": "textbox"},
            }
        elif self._tipo == "matriculas":
            # Obtener alumnos
            alumnos = self._database.obtener_todos_alumnos()
            alumnos_lista = [f"{a[0]} - {a[1]} {a[2]} ({a[3]})" for a in alumnos]
            
            anio_actual = datetime.now().year
            anios_lista = [
                f"{anio_actual - 2}-{anio_actual - 1}",
                f"{anio_actual - 1}-{anio_actual}",
                f"{anio_actual}-{anio_actual + 1}",
                f"{anio_actual + 1}-{anio_actual + 2}"
            ]
            
            return {
                "id_alumno": {"label": "* Alumno:", "requerido": True, "tipo": "combobox", "valores": alumnos_lista},
                "anio_academico": {"label": "* Año Académico:", "requerido": True, "tipo": "combobox", "valores": anios_lista},
                "fecha_matricula": {"label": "* Fecha Matrícula (AAAA-MM-DD):", "requerido": True},
            }
        elif self._tipo == "convocatorias":
            anio_actual = datetime.now().year
            anios_lista = [
                f"{anio_actual - 1}-{anio_actual}",
                f"{anio_actual}-{anio_actual + 1}",
                f"{anio_actual + 1}-{anio_actual + 2}"
            ]
            
            return {
                "nombre": {"label": "* Nombre:", "requerido": True, "tipo": "combobox", "valores": ["1ª Evaluación", "2ª Evaluación", "Final", "Extraordinaria"]},
                "anio_academico": {"label": "* Año Académico:", "requerido": True, "tipo": "combobox", "valores": anios_lista},
                "fecha_inicio": {"label": "Fecha Inicio (AAAA-MM-DD):"},
                "fecha_fin": {"label": "Fecha Fin (AAAA-MM-DD):"},
            }
        
        return {}
    
    def _cargar_datos(self):
        """Carga los datos del registro a editar"""
        try:
            if self._tipo == "alumnos":
                alumno = self._database.obtener_alumno_por_id(self._id_registro)
                if alumno:
                    self._campos["nombre"]["var"].set(alumno[1])
                    self._campos["apellidos"]["var"].set(alumno[2])
                    self._campos["dni"]["var"].set(alumno[3])
                    self._campos["fecha_nacimiento"]["var"].set(alumno[4] if alumno[4] else "")
                    self._campos["telefono"]["var"].set(alumno[5] if alumno[5] else "")
                    self._campos["email"]["var"].set(alumno[6] if alumno[6] else "")
                    self._campos["direccion"]["widget"].delete("1.0", "end")
                    self._campos["direccion"]["widget"].insert("1.0", alumno[7] if alumno[7] else "")
            elif self._tipo == "profesores":
                profesor = self._database.obtener_profesor_por_id(self._id_registro)
                if profesor:
                    self._campos["nombre"]["var"].set(profesor[1])
                    self._campos["apellidos"]["var"].set(profesor[2])
                    self._campos["dni"]["var"].set(profesor[3])
                    self._campos["telefono"]["var"].set(profesor[4] if profesor[4] else "")
                    self._campos["email"]["var"].set(profesor[5] if profesor[5] else "")
                    self._campos["especialidad"]["var"].set(profesor[6] if profesor[6] else "")
            elif self._tipo == "direccion":
                direccion = self._database.obtener_direccion_por_id(self._id_registro)
                if direccion:
                    # Buscar y seleccionar el profesor en el combobox
                    id_prof = direccion[1]
                    self._campos["id_profesor"]["var"].set(f"{id_prof} - ")  # Simplificado
                    self._campos["cargo"]["var"].set(direccion[2])
                    self._campos["fecha_inicio"]["var"].set(direccion[3])
                    self._campos["fecha_fin"]["var"].set(direccion[4] if direccion[4] else "")
            elif self._tipo == "aulas":
                aula = self._database.obtener_aula_por_id(self._id_registro)
                if aula:
                    self._campos["numero"]["var"].set(aula[1])
                    self._campos["capacidad"]["var"].set(str(aula[2]))
                    self._campos["tipo"]["var"].set(aula[3])
                    self._campos["equipamiento"]["widget"].delete("1.0", "end")
                    self._campos["equipamiento"]["widget"].insert("1.0", aula[4] if aula[4] else "")
            elif self._tipo == "asignaturas":
                asignatura = self._database.obtener_asignatura_por_id(self._id_registro)
                if asignatura:
                    self._campos["nombre"]["var"].set(asignatura[1])
                    self._campos["departamento"]["var"].set(asignatura[2])
                    self._campos["curso"]["var"].set(asignatura[3] if asignatura[3] else "")
                    self._campos["horas_semanales"]["var"].set(str(asignatura[4]))
            elif self._tipo == "materiales":
                material = self._database.obtener_material_por_id(self._id_registro)
                if material:
                    self._campos["nombre"]["var"].set(material[1])
                    self._campos["descripcion"]["widget"].delete("1.0", "end")
                    self._campos["descripcion"]["widget"].insert("1.0", material[2] if material[2] else "")
                    self._campos["cantidad"]["var"].set(str(material[3]))
                    if material[4]:
                        self._campos["id_aula"]["var"].set(f"{material[4]} - ")
                    else:
                        self._campos["id_aula"]["var"].set("Sin asignar")
                    self._campos["estado"]["var"].set(material[5])
            elif self._tipo == "convocatorias":
                convocatoria = self._database.obtener_convocatoria_por_id(self._id_registro)
                if convocatoria:
                    self._campos["nombre"]["var"].set(convocatoria[1])
                    self._campos["anio_academico"]["var"].set(convocatoria[2])
                    self._campos["fecha_inicio"]["var"].set(convocatoria[3] if convocatoria[3] else "")
                    self._campos["fecha_fin"]["var"].set(convocatoria[4] if convocatoria[4] else "")
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar datos:\n{str(e)}")
    
    def _obtener_valor_campo(self, campo):
        """Obtiene el valor de un campo según su tipo"""
        if self._campos[campo]["var"]:
            return self._campos[campo]["var"].get()
        else:
            # Es un textbox
            return self._campos[campo]["widget"].get("1.0", "end-1c").strip()
    
    def _guardar(self):
        """Guarda el registro"""
        try:
            if self._tipo == "alumnos":
                self._guardar_alumno()
            elif self._tipo == "profesores":
                self._guardar_profesor()
            elif self._tipo == "direccion":
                self._guardar_direccion()
            elif self._tipo == "aulas":
                self._guardar_aula()
            elif self._tipo == "asignaturas":
                self._guardar_asignatura()
            elif self._tipo == "materiales":
                self._guardar_material()
            elif self._tipo == "clases":
                self._guardar_clase()
            elif self._tipo == "matriculas":
                self._guardar_matricula()
            elif self._tipo == "convocatorias":
                self._guardar_convocatoria()
            else:
                messagebox.showwarning("No implementado", f"La gestión de {self._tipo} aún no está implementada")
                return
            
            messagebox.showinfo("Éxito", "Registro guardado correctamente")
            self._callback()
            self.destroy()
        
        except ValueError as e:
            messagebox.showerror("Error de validación", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar:\n{str(e)}")
    
    def _guardar_alumno(self):
        """Guarda o actualiza un alumno"""
        alumno = Alumno()
        alumno.nombre = self._obtener_valor_campo("nombre")
        alumno.apellidos = self._obtener_valor_campo("apellidos")
        alumno.dni = self._obtener_valor_campo("dni")
        alumno.fecha_nacimiento = self._obtener_valor_campo("fecha_nacimiento")
        alumno.telefono = self._obtener_valor_campo("telefono")
        alumno.email = self._obtener_valor_campo("email")
        alumno.direccion = self._obtener_valor_campo("direccion")
        alumno.activo = True
        
        if self._id_registro:
            # Actualizar
            alumno.id_alumno = self._id_registro
            self._database.actualizar_alumno(alumno)
        else:
            # Crear nuevo
            self._database.crear_alumno(alumno)
    
    def _guardar_profesor(self):
        """Guarda o actualiza un profesor"""
        profesor = Profesor()
        profesor.nombre = self._obtener_valor_campo("nombre")
        profesor.apellidos = self._obtener_valor_campo("apellidos")
        profesor.dni = self._obtener_valor_campo("dni")
        profesor.telefono = self._obtener_valor_campo("telefono")
        profesor.email = self._obtener_valor_campo("email")
        profesor.especialidad = self._obtener_valor_campo("especialidad")
        profesor.activo = True
        
        if self._id_registro:
            # Actualizar
            profesor.id_profesor = self._id_registro
            self._database.actualizar_profesor(profesor)
        else:
            # Crear nuevo
            self._database.crear_profesor(profesor)
    
    def _guardar_direccion(self):
        """Guarda o actualiza un miembro de dirección"""
        direccion = Direccion()
        
        # Extraer ID del profesor del combobox (formato: "ID - Nombre Apellidos")
        profesor_seleccionado = self._obtener_valor_campo("id_profesor")
        id_profesor = int(profesor_seleccionado.split(" - ")[0])
        
        direccion.id_profesor = id_profesor
        direccion.cargo = self._obtener_valor_campo("cargo")
        direccion.fecha_inicio = self._obtener_valor_campo("fecha_inicio")
        fecha_fin = self._obtener_valor_campo("fecha_fin")
        direccion.fecha_fin = fecha_fin if fecha_fin else None
        direccion.activo = True
        
        if self._id_registro:
            direccion.id_direccion = self._id_registro
            self._database.actualizar_direccion(direccion)
        else:
            self._database.crear_direccion(direccion)
    
    def _guardar_aula(self):
        """Guarda o actualiza un aula"""
        aula = Aula()
        aula.numero = self._obtener_valor_campo("numero")
        aula.capacidad = int(self._obtener_valor_campo("capacidad"))
        aula.tipo = self._obtener_valor_campo("tipo")
        aula.equipamiento = self._obtener_valor_campo("equipamiento")
        aula.activo = True
        
        if self._id_registro:
            aula.id_aula = self._id_registro
            self._database.actualizar_aula(aula)
        else:
            self._database.crear_aula(aula)
    
    def _guardar_asignatura(self):
        """Guarda o actualiza una asignatura"""
        asignatura = Asignatura()
        asignatura.nombre = self._obtener_valor_campo("nombre")
        asignatura.departamento = self._obtener_valor_campo("departamento")
        asignatura.curso = self._obtener_valor_campo("curso")
        horas = self._obtener_valor_campo("horas_semanales")
        asignatura.horas_semanales = int(horas) if horas else 0
        asignatura.activo = True
        
        if self._id_registro:
            asignatura.id_asignatura = self._id_registro
            self._database.actualizar_asignatura(asignatura)
        else:
            self._database.crear_asignatura(asignatura)
    
    def _guardar_material(self):
        """Guarda o actualiza un material"""
        material = Material()
        material.nombre = self._obtener_valor_campo("nombre")
        material.descripcion = self._obtener_valor_campo("descripcion")
        material.cantidad = int(self._obtener_valor_campo("cantidad"))
        
        # Extraer ID del aula (formato: "ID - Aula Numero" o "Sin asignar")
        aula_seleccionada = self._obtener_valor_campo("id_aula")
        if aula_seleccionada == "Sin asignar":
            material.id_aula = None
        else:
            material.id_aula = int(aula_seleccionada.split(" - ")[0])
        
        material.estado = self._obtener_valor_campo("estado")
        
        if self._id_registro:
            material.id_material = self._id_registro
            self._database.actualizar_material(material)
        else:
            self._database.crear_material(material)
    
    def _guardar_clase(self):
        """Guarda o actualiza una clase"""
        clase = Clase()
        
        # Extraer IDs de los combobox
        profesor_sel = self._obtener_valor_campo("id_profesor")
        aula_sel = self._obtener_valor_campo("id_aula")
        asignatura_sel = self._obtener_valor_campo("id_asignatura")
        
        clase.id_profesor = int(profesor_sel.split(" - ")[0])
        clase.id_aula = int(aula_sel.split(" - ")[0])
        clase.id_asignatura = int(asignatura_sel.split(" - ")[0])
        clase.anio_academico = self._obtener_valor_campo("anio_academico")
        clase.horario = self._obtener_valor_campo("horario")
        
        if self._id_registro:
            clase.id_clase = self._id_registro
            self._database.actualizar_clase(clase)
        else:
            self._database.crear_clase(clase)
    
    def _guardar_matricula(self):
        """Guarda o actualiza una matrícula"""
        matricula = Matricula()
        
        # Extraer ID del alumno
        alumno_sel = self._obtener_valor_campo("id_alumno")
        matricula.id_alumno = int(alumno_sel.split(" - ")[0])
        matricula.anio_academico = self._obtener_valor_campo("anio_academico")
        matricula.fecha_matricula = self._obtener_valor_campo("fecha_matricula")
        matricula.activo = True
        
        if self._id_registro:
            matricula.id_matricula = self._id_registro
            self._database.actualizar_matricula(matricula)
        else:
            self._database.crear_matricula(matricula)
    
    def _guardar_convocatoria(self):
        """Guarda o actualiza una convocatoria"""
        from Models.convocatoria_modelo import Convocatoria
        
        convocatoria = Convocatoria()
        convocatoria.nombre = self._obtener_valor_campo("nombre")
        convocatoria.anio_academico = self._obtener_valor_campo("anio_academico")
        convocatoria.fecha_inicio = self._obtener_valor_campo("fecha_inicio")
        convocatoria.fecha_fin = self._obtener_valor_campo("fecha_fin")
        
        if self._id_registro:
            convocatoria.id_convocatoria = self._id_registro
            self._database.actualizar_convocatoria(convocatoria)
        else:
            self._database.crear_convocatoria(convocatoria)
