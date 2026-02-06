class Matricula:
    """Modelo para representar la matrícula de un alumno en un año académico"""
    
    def __init__(self, id_matricula=None, id_alumno=None, anio_academico="", 
                 fecha_matricula="", activo=True):
        self._id_matricula = id_matricula
        self._id_alumno = id_alumno
        self._anio_academico = anio_academico  # "2024-2025"
        self._fecha_matricula = fecha_matricula
        self._activo = activo
    
    # Propiedades
    @property
    def id_matricula(self):
        return self._id_matricula
    
    @id_matricula.setter
    def id_matricula(self, value):
        self._id_matricula = value
    
    @property
    def id_alumno(self):
        return self._id_alumno
    
    @id_alumno.setter
    def id_alumno(self, value):
        if value is None:
            raise ValueError("Debe asignarse un alumno")
        self._id_alumno = value
    
    @property
    def anio_academico(self):
        return self._anio_academico
    
    @anio_academico.setter
    def anio_academico(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El año académico no puede estar vacío")
        self._anio_academico = value.strip()
    
    @property
    def fecha_matricula(self):
        return self._fecha_matricula
    
    @fecha_matricula.setter
    def fecha_matricula(self, value):
        self._fecha_matricula = value
    
    @property
    def activo(self):
        return self._activo
    
    @activo.setter
    def activo(self, value):
        self._activo = bool(value)
    
    def __str__(self):
        return f"Matricula(Alumno ID: {self.id_alumno}, Año: {self.anio_academico})"
