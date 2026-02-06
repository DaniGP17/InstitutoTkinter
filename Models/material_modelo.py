class Material:
    """Modelo para representar un material del instituto"""
    
    def __init__(self, id_material=None, nombre="", descripcion="", 
                 cantidad=0, id_aula=None, estado="Bueno"):
        self._id_material = id_material
        self._nombre = nombre
        self._descripcion = descripcion
        self._cantidad = cantidad
        self._id_aula = id_aula
        self._estado = estado  # "Bueno", "Regular", "Malo", "En reparación"
    
    # Propiedades
    @property
    def id_material(self):
        return self._id_material
    
    @id_material.setter
    def id_material(self, value):
        self._id_material = value
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("El nombre del material no puede estar vacío")
        self._nombre = value.strip()
    
    @property
    def descripcion(self):
        return self._descripcion
    
    @descripcion.setter
    def descripcion(self, value):
        self._descripcion = value.strip() if value else ""
    
    @property
    def cantidad(self):
        return self._cantidad
    
    @cantidad.setter
    def cantidad(self, value):
        try:
            cantidad_int = int(value)
            if cantidad_int < 0:
                raise ValueError("La cantidad no puede ser negativa")
            self._cantidad = cantidad_int
        except (ValueError, TypeError):
            raise ValueError("La cantidad debe ser un número válido")
    
    @property
    def id_aula(self):
        return self._id_aula
    
    @id_aula.setter
    def id_aula(self, value):
        self._id_aula = value
    
    @property
    def estado(self):
        return self._estado
    
    @estado.setter
    def estado(self, value):
        estados_validos = ["Bueno", "Regular", "Malo", "En reparación"]
        if value not in estados_validos:
            raise ValueError(f"El estado debe ser uno de: {', '.join(estados_validos)}")
        self._estado = value
    
    def __str__(self):
        return f"Material({self.nombre}, Cantidad: {self.cantidad}, Estado: {self.estado})"
