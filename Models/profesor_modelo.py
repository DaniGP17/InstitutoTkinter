class Profesor:
    """Modelo para representar un profesor del instituto"""
    
    def __init__(self, id_profesor=None, nombre="", apellidos="", dni="", 
                 telefono="", email="", especialidad="", activo=True):
        self._id_profesor = id_profesor
        self._nombre = nombre
        self._apellidos = apellidos
        self._dni = dni
        self._telefono = telefono
        self._email = email
        self._especialidad = especialidad
        self._activo = activo
    
    # Propiedades
    @property
    def id_profesor(self):
        return self._id_profesor
    
    @id_profesor.setter
    def id_profesor(self, value):
        self._id_profesor = value
    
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
    def especialidad(self):
        return self._especialidad
    
    @especialidad.setter
    def especialidad(self, value):
        self._especialidad = value.strip() if value else ""
    
    @property
    def activo(self):
        return self._activo
    
    @activo.setter
    def activo(self, value):
        self._activo = bool(value)
    
    @property
    def nombre_completo(self):
        """Retorna el nombre completo del profesor"""
        return f"{self._nombre} {self._apellidos}"
    
    def __str__(self):
        return f"Profesor({self.nombre_completo}, Especialidad: {self.especialidad})"
