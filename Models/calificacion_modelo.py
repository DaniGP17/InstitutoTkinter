class Calificacion:
    """Modelo para representar una calificación de un alumno en una asignatura"""
    
    def __init__(self, id_calificacion=None, id_matricula=None, id_clase=None, 
                 id_convocatoria=None, nota=None, observaciones=""):
        self._id_calificacion = id_calificacion
        self._id_matricula = id_matricula
        self._id_clase = id_clase
        self._id_convocatoria = id_convocatoria
        self._nota = nota
        self._observaciones = observaciones
    
    # Propiedades
    @property
    def id_calificacion(self):
        return self._id_calificacion
    
    @id_calificacion.setter
    def id_calificacion(self, value):
        self._id_calificacion = value
    
    @property
    def id_matricula(self):
        return self._id_matricula
    
    @id_matricula.setter
    def id_matricula(self, value):
        if value is None:
            raise ValueError("Debe asignarse una matrícula")
        self._id_matricula = value
    
    @property
    def id_clase(self):
        return self._id_clase
    
    @id_clase.setter
    def id_clase(self, value):
        if value is None:
            raise ValueError("Debe asignarse una clase")
        self._id_clase = value
    
    @property
    def id_convocatoria(self):
        return self._id_convocatoria
    
    @id_convocatoria.setter
    def id_convocatoria(self, value):
        if value is None:
            raise ValueError("Debe asignarse una convocatoria")
        self._id_convocatoria = value
    
    @property
    def nota(self):
        return self._nota
    
    @nota.setter
    def nota(self, value):
        if value is None:
            self._nota = None
            return
        try:
            nota_float = float(value)
            if nota_float < 0 or nota_float > 10:
                raise ValueError("La nota debe estar entre 0 y 10")
            self._nota = round(nota_float, 2)
        except (ValueError, TypeError):
            raise ValueError("La nota debe ser un número válido entre 0 y 10")
    
    @property
    def observaciones(self):
        return self._observaciones
    
    @observaciones.setter
    def observaciones(self, value):
        self._observaciones = value.strip() if value else ""
    
    def __str__(self):
        return f"Calificacion(Nota: {self.nota}, Matrícula ID: {self.id_matricula})"
