class Cliente:
    def __init__(self, id=None, nombre=None, email=None, direccion=None, telefono=None):
        self.id = id
        self.nombre = nombre
        self.email = email
        self.direccion = direccion
        self.telefono = telefono

    def to_json(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "direccion": self.direccion,
            "telefono": self.telefono
        }
