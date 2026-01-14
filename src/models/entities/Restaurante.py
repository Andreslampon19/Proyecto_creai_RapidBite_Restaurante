class Restaurante:
    def __init__(
        self,
        id=None,
        nombre=None,
        direccion=None,
        telefono=None,
        logo=None,
        canal_youtube=None
    ):
        self.id = id
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.logo = logo
        self.canal_youtube = canal_youtube

    def to_json(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "direccion": self.direccion,
            "telefono": self.telefono,
            "logo": self.logo,
            "canal_youtube": self.canal_youtube
        }
