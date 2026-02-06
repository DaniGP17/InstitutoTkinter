class Asignatura:
    """Modelo para representar una asignatura del instituto"""
    
    def __init__(self, id_asignatura=None, nombre="", departamento="", 
                 curso="", horas_semanales=0, activo=True):
        self._id_asignatura = id_asignatura
        self._nombre = nombre
        self._departamento = departamento
        self._curso = curso  # "1º ESO", "2º ESO", "1º BACH", etc.
        self._horas_semanales = horas_semanales
        self._activo = activo
    
    # Propiedades
    @property
    def id_asignatura(self):
        return self._id_asignatura
    
    @id_asignatura.setter
    def id_asignatura(self, value):
        self._id_asignatura = value
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El nombre de la asignatura no puede estar vacío")
        self._nombre = value.strip()
    
    @property
    def departamento(self):
        return self._departamento
    
    @departamento.setter
    def departamento(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El departamento no puede estar vacío")
        self._departamento = value.strip()
    
    @property
    def curso(self):
        return self._curso
    
    @curso.setter
    def curso(self, value):
        self._curso = value.strip() if value else ""
    
    @property
    def horas_semanales(self):
        return self._horas_semanales
    
    @horas_semanales.setter
    def horas_semanales(self, value):
        try:
            horas = int(value)
            if horas < 0:
                raise ValueError("Las horas semanales no pueden ser negativas")
            self._horas_semanales = horas
        except (ValueError, TypeError):
            raise ValueError("Las horas semanales deben ser un número válido")
    
    @property
    def activo(self):
        return self._activo
    
    @activo.setter
    def activo(self, value):
        self._activo = bool(value)
    
    def __str__(self):
        return f"Asignatura({self.nombre}, Depto: {self.departamento})"
