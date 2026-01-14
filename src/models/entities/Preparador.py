class Preparador:
    def __init__(self, id=None, nombre=None, rol=None):
        self.id = id
        self.nombre = nombre
        self.rol = rol

    def to_json(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "rol": self.rol
        }
