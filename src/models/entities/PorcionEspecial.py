class PorcionEspecial:
    def __init__(self, id=None, nombre=None, descripcion=None, platillo_id=None):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.platillo_id = platillo_id

    def to_json(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "platillo_id": self.platillo_id
        }
