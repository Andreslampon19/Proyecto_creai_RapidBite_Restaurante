from src.utils.DateFormat import DateFormat

class Platillos():
# Contructor 
    def __init__(self, id, nombre = None, descripcion = None, precio = None):
# Atributos
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion 
        self.precio = precio

    def to_json(self):
        return{
            "id" : self.id, 
            "nombre" : self.nombre,
            "descripcion" : self.descripcion,
            "precio" : self.precio
        }



