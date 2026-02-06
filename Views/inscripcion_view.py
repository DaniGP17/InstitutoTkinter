import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
from Models.alumno_modelo import Alumno
from Models.matricula_modelo import Matricula
from Controllers.database_controller import DatabaseController


class InscripcionView(ctk.CTkToplevel):
    """Vista para la inscripción de alumnos"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self._database = DatabaseController()
        self._configurar_ventana()
        self._crear_interfaz()
    
    def _configurar_ventana(self):
        """Configura la ventana de inscripción"""
        self.title("Inscripción de Alumnos")
        
        # Establecer geometría después de que la ventana se actualice
        def set_geometry():
            width = 700
            height = 800
            x = (self.winfo_screenwidth() // 2) - (width // 2)
            y = (self.winfo_screenheight() // 2) - (height // 2)
            self.geometry(f'{width}x{height}+{x}+{y}')
        
        self.after(100, set_geometry)
    
    def _crear_interfaz(self):
        """Crea la interfaz del formulario de inscripción"""
        # Frame principal con scroll
        main_frame = ctk.CTkScrollableFrame(self)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        ctk.CTkLabel(
            main_frame,
            text="Formulario de Inscripción de Alumno",
            font=("Arial", 24, "bold")
        ).pack(pady=20)
        
        # Frame para el formulario
        form_frame = ctk.CTkFrame(main_frame)
        form_frame.pack(padx=20, pady=10, fill='both')
        
        # Variables para los campos
        self.var_nombre = ctk.StringVar()
        self.var_apellidos = ctk.StringVar()
        self.var_dni = ctk.StringVar()
        self.var_fecha_nac = ctk.StringVar()
        self.var_telefono = ctk.StringVar()
        self.var_email = ctk.StringVar()
        self.var_direccion = ctk.StringVar()
        self.var_anio_academico = ctk.StringVar(value=f"{datetime.now().year}-{datetime.now().year + 1}")
        
        # Crear campos del formulario
        campos = [
            ("* Nombre:", self.var_nombre, False),
            ("* Apellidos:", self.var_apellidos, False),
            ("* DNI:", self.var_dni, False),
            ("Fecha de Nacimiento (AAAA-MM-DD):", self.var_fecha_nac, False),
            ("Teléfono:", self.var_telefono, False),
            ("Email:", self.var_email, False),
            ("Dirección:", self.var_direccion, True),
            ("* Año Académico:", self.var_anio_academico, False),
        ]
        
        row = 0
        for label_text, variable, multiline in campos:
            # Label
            ctk.CTkLabel(
                form_frame,
                text=label_text,
                font=("Arial", 13),
                anchor='w'
            ).grid(row=row, column=0, sticky='w', padx=20, pady=10)
            
            # Entry o Textbox
            if multiline:
                entry = ctk.CTkTextbox(
                    form_frame,
                    width=350,
                    height=80,
                    font=("Arial", 12)
                )
                entry.grid(row=row, column=1, padx=20, pady=10, sticky='ew')
                # Guardar referencia para obtener el valor después
                if variable == self.var_direccion:
                    self.textbox_direccion = entry
            else:
                entry = ctk.CTkEntry(
                    form_frame,
                    textvariable=variable,
                    width=350,
                    font=("Arial", 12)
                )
                entry.grid(row=row, column=1, padx=20, pady=10, sticky='ew')
            
            row += 1
        
        # Nota de campos obligatorios
        ctk.CTkLabel(
            form_frame,
            text="* Campos obligatorios",
            font=("Arial", 11, "italic"),
            text_color="gray"
        ).grid(row=row, column=0, columnspan=2, pady=10)
        
        # Frame para botones
        botones_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        botones_frame.pack(pady=20)
        
        # Botón Guardar
        ctk.CTkButton(
            botones_frame,
            text="Inscribir Alumno",
            command=self._guardar_alumno,
            font=("Arial", 14, "bold"),
            width=200,
            height=40,
            fg_color="green",
            hover_color="darkgreen"
        ).pack(side='left', padx=10)
        
        # Botón Limpiar
        ctk.CTkButton(
            botones_frame,
            text="Limpiar Formulario",
            command=self._limpiar_formulario,
            font=("Arial", 14),
            width=200,
            height=40
        ).pack(side='left', padx=10)
        
        # Botón Cerrar
        ctk.CTkButton(
            botones_frame,
            text="Cerrar",
            command=self.destroy,
            font=("Arial", 14),
            width=150,
            height=40,
            fg_color="gray",
            hover_color="darkgray"
        ).pack(side='left', padx=10)
    
    def _validar_campos(self) -> bool:
        """Valida los campos del formulario"""
        if not self.var_nombre.get().strip():
            messagebox.showwarning("Campo requerido", "El nombre es obligatorio")
            return False
        
        if not self.var_apellidos.get().strip():
            messagebox.showwarning("Campo requerido", "Los apellidos son obligatorios")
            return False
        
        if not self.var_dni.get().strip():
            messagebox.showwarning("Campo requerido", "El DNI es obligatorio")
            return False
        
        if not self.var_anio_academico.get().strip():
            messagebox.showwarning("Campo requerido", "El año académico es obligatorio")
            return False
        
        # Validar formato de fecha si se ingresó
        if self.var_fecha_nac.get().strip():
            try:
                datetime.strptime(self.var_fecha_nac.get().strip(), "%Y-%m-%d")
            except ValueError:
                messagebox.showwarning("Formato incorrecto", "La fecha debe tener el formato AAAA-MM-DD")
                return False
        
        # Validar email si se ingresó
        if self.var_email.get().strip() and "@" not in self.var_email.get():
            messagebox.showwarning("Email inválido", "El email debe contener el símbolo @")
            return False
        
        return True
    
    def _guardar_alumno(self):
        """Guarda el alumno y crea su matrícula"""
        if not self._validar_campos():
            return
        
        try:
            # Crear objeto Alumno
            alumno = Alumno()
            alumno.nombre = self.var_nombre.get()
            alumno.apellidos = self.var_apellidos.get()
            alumno.dni = self.var_dni.get()
            alumno.fecha_nacimiento = self.var_fecha_nac.get().strip()
            alumno.telefono = self.var_telefono.get()
            alumno.email = self.var_email.get()
            alumno.direccion = self.textbox_direccion.get("1.0", "end-1c").strip()
            alumno.activo = True
            
            # Verificar si el DNI ya existe
            existe = self._database.obtener_alumno_por_dni(alumno.dni)
            if existe:
                messagebox.showerror("Error", "Ya existe un alumno con ese DNI")
                return
            
            # Guardar alumno
            id_alumno = self._database.crear_alumno(alumno)
            
            # Crear matrícula para el año académico
            matricula = Matricula()
            matricula.id_alumno = id_alumno
            matricula.anio_academico = self.var_anio_academico.get()
            matricula.fecha_matricula = datetime.now().strftime("%Y-%m-%d")
            matricula.activo = True
            
            self._database.crear_matricula(matricula)
            
            messagebox.showinfo(
                "Éxito", 
                f"Alumno inscrito correctamente\n\n"
                f"Nombre: {alumno.nombre_completo}\n"
                f"DNI: {alumno.dni}\n"
                f"Año académico: {matricula.anio_academico}"
            )
            
            self._limpiar_formulario()
            
        except ValueError as e:
            messagebox.showerror("Error de validación", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo inscribir el alumno:\n{str(e)}")
    
    def _limpiar_formulario(self):
        """Limpia todos los campos del formulario"""
        self.var_nombre.set("")
        self.var_apellidos.set("")
        self.var_dni.set("")
        self.var_fecha_nac.set("")
        self.var_telefono.set("")
        self.var_email.set("")
        self.textbox_direccion.delete("1.0", "end")
        self.var_anio_academico.set(f"{datetime.now().year}-{datetime.now().year + 1}")
