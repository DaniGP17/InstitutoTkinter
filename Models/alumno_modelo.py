class Alumno:
    """Modelo para representar un alumno del instituto"""
    
    def __init__(self, id_alumno=None, nombre="", apellidos="", dni="", fecha_nacimiento="", 
                 telefono="", email="", direccion="", activo=True):
        self._id_alumno = id_alumno
        self._nombre = nombre
        self._apellidos = apellidos
        self._dni = dni
        self._fecha_nacimiento = fecha_nacimiento
        self._telefono = telefono
        self._email = email
        self._direccion = direccion
        self._activo = activo
    
    # Propiedades para la interfaz gráfica
    @property
    def id_alumno(self):
        return self._id_alumno
    
    @id_alumno.setter
    def id_alumno(self, value):
        self._id_alumno = value
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = value.strip()
    
    @property
    def apellidos(self):
        return self._apellidos
    
    @apellidos.setter
    def apellidos(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("Los apellidos no pueden estar vacíos")
        self._apellidos = value.strip()
    
    @property
    def dni(self):
        return self._dni
    
    @dni.setter
    def dni(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El DNI no puede estar vacío")
        self._dni = value.strip().upper()
    
    @property
    def fecha_nacimiento(self):
        return self._fecha_nacimiento
    
    @fecha_nacimiento.setter
    def fecha_nacimiento(self, value):
        self._fecha_nacimiento = value
    
    @property
    def telefono(self):
        return self._telefono
    
    @telefono.setter
    def telefono(self, value):
        self._telefono = value.strip() if value else ""
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        if value and "@" not in value:
            raise ValueError("El email no es válido")
        self._email = value.strip() if value else ""
    
    @property
    def direccion(self):
        return self._direccion
    
    @direccion.setter
    def direccion(self, value):
        self._direccion = value.strip() if value else ""
    
    @property
    def activo(self):
        return self._activo
    
    @activo.setter
    def activo(self, value):
        self._activo = bool(value)
    
    @property
    def nombre_completo(self):
        """Retorna el nombre completo del alumno"""
        return f"{self._nombre} {self._apellidos}"
    
    def __str__(self):
        return f"Alumno({self.nombre_completo}, DNI: {self.dni})"
