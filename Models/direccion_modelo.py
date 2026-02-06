class Direccion:
    """Modelo para representar un miembro de la dirección del instituto"""
    
    def __init__(self, id_direccion=None, id_profesor=None, cargo="", 
                 fecha_inicio="", fecha_fin=None, activo=True):
        self._id_direccion = id_direccion
        self._id_profesor = id_profesor
        self._cargo = cargo  # "Director", "Jefe de Estudios", "Secretario"
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin
        self._activo = activo
    
    # Propiedades
    @property
    def id_direccion(self):
        return self._id_direccion
    
    @id_direccion.setter
    def id_direccion(self, value):
        self._id_direccion = value
    
    @property
    def id_profesor(self):
        return self._id_profesor
    
    @id_profesor.setter
    def id_profesor(self, value):
        if value is None:
            raise ValueError("Debe asignarse un profesor")
        self._id_profesor = value
    
    @property
    def cargo(self):
        return self._cargo
    
    @cargo.setter
    def cargo(self, value):
        cargos_validos = ["Director", "Jefe de Estudios", "Secretario"]
        if value not in cargos_validos:
            raise ValueError(f"El cargo debe ser uno de: {', '.join(cargos_validos)}")
        self._cargo = value
    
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
    
    @property
    def activo(self):
        return self._activo
    
    @activo.setter
    def activo(self, value):
        self._activo = bool(value)
    
    def __str__(self):
        return f"Direccion(Cargo: {self.cargo}, Profesor ID: {self.id_profesor})"