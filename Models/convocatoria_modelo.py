class Convocatoria:
    """Modelo para representar una convocatoria de evaluación"""
    
    def __init__(self, id_convocatoria=None, nombre="", anio_academico="", 
                 fecha_inicio="", fecha_fin=""):
        self._id_convocatoria = id_convocatoria
        self._nombre = nombre  # "1ª Evaluación", "2ª Evaluación", "Final", "Extraordinaria"
        self._anio_academico = anio_academico
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin
    
    # Propiedades
    @property
    def id_convocatoria(self):
        return self._id_convocatoria
    
    @id_convocatoria.setter
    def id_convocatoria(self, value):
        self._id_convocatoria = value
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El nombre de la convocatoria no puede estar vacío")
        self._nombre = value.strip()
    
    @property
    def anio_academico(self):
        return self._anio_academico
    
    @anio_academico.setter
    def anio_academico(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El año académico no puede estar vacío")
        self._anio_academico = value.strip()
    
    @property
    def fecha_inicio(self):
        return self._fecha_inicio
    
    @fecha_inicio.setter
    def fecha_inicio(self, value):
        self._fecha_inicio = value
    
    @property
    def fecha_fin(self):
        return self._fecha_fin
    
    @fecha_fin.setter
    def fecha_fin(self, value):
        self._fecha_fin = value
    
    def __str__(self):
        return f"Convocatoria({self.nombre}, Año: {self.anio_academico})"
