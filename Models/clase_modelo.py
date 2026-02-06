class Clase:
    """Modelo para representar una clase (relación entre profesor, aula, asignatura y año académico)"""
    
    def __init__(self, id_clase=None, id_profesor=None, id_aula=None, 
                 id_asignatura=None, anio_academico="", horario=""):
        self._id_clase = id_clase
        self._id_profesor = id_profesor
        self._id_aula = id_aula
        self._id_asignatura = id_asignatura
        self._anio_academico = anio_academico  # "2024-2025"
        self._horario = horario  # "Lunes 8:00-9:00, Miércoles 10:00-11:00"
    
    # Propiedades
    @property
    def id_clase(self):
        return self._id_clase
    
    @id_clase.setter
    def id_clase(self, value):
        self._id_clase = value
    
    @property
    def id_profesor(self):
        return self._id_profesor
    
    @id_profesor.setter
    def id_profesor(self, value):
        if value is None:
            raise ValueError("Debe asignarse un profesor")
        self._id_profesor = value
    
    @property
    def id_aula(self):
        return self._id_aula
    
    @id_aula.setter
    def id_aula(self, value):
        if value is None:
            raise ValueError("Debe asignarse un aula")
        self._id_aula = value
    
    @property
    def id_asignatura(self):
        return self._id_asignatura
    
    @id_asignatura.setter
    def id_asignatura(self, value):
        if value is None:
            raise ValueError("Debe asignarse una asignatura")
        self._id_asignatura = value
    
    @property
    def anio_academico(self):
        return self._anio_academico
    
    @anio_academico.setter
    def anio_academico(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El año académico no puede estar vacío")
        self._anio_academico = value.strip()
    
    @property
    def horario(self):
        return self._horario
    
    @horario.setter
    def horario(self, value):
        self._horario = value.strip() if value else ""
    
    def __str__(self):
        return f"Clase(ID: {self.id_clase}, Año: {self.anio_academico})"
