class Repartidor:
    def __init__(self, id=None, nombre=None, telefono=None, vehiculo=None):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono
        self.vehiculo = vehiculo

    def to_json(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "telefono": self.telefono,
            "vehiculo": self.vehiculo
        }
