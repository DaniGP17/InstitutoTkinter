class Aula:
    """Modelo para representar un aula del instituto"""
    
    def __init__(self, id_aula=None, numero="", capacidad=0, tipo="", 
                 equipamiento="", activo=True):
        self._id_aula = id_aula
        self._numero = numero
        self._capacidad = capacidad
        self._tipo = tipo  # "Estándar", "Laboratorio", "Informática", "Taller", etc.
        self._equipamiento = equipamiento
        self._activo = activo
    
    # Propiedades
    @property
    def id_aula(self):
        return self._id_aula
    
    @id_aula.setter
    def id_aula(self, value):
        self._id_aula = value
    
    @property
    def numero(self):
        return self._numero
    
    @numero.setter
    def numero(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El número de aula no puede estar vacío")
        self._numero = value.strip()
    
    @property
    def capacidad(self):
        return self._capacidad
    
    @capacidad.setter
    def capacidad(self, value):
        try:
            capacidad_int = int(value)
            if capacidad_int <= 0:
                raise ValueError("La capacidad debe ser mayor que 0")
            self._capacidad = capacidad_int
        except (ValueError, TypeError):
            raise ValueError("La capacidad debe ser un número válido")
    
    @property
    def tipo(self):
        return self._tipo
    
    @tipo.setter
    def tipo(self, value):
        self._tipo = value.strip() if value else "Estándar"
    
    @property
    def equipamiento(self):
        return self._equipamiento
    
    @equipamiento.setter
    def equipamiento(self, value):
        self._equipamiento = value.strip() if value else ""
    
    @property
    def activo(self):
        return self._activo
    
    @activo.setter
    def activo(self, value):
        self._activo = bool(value)
    
    def __str__(self):
        return f"Aula({self.numero}, Capacidad: {self.capacidad}, Tipo: {self.tipo})"
