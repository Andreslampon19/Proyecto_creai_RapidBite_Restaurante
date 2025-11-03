

class Promocion:
    def __init__(self, id, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.tipo_descuento = tipo_descuento
        self.valor = valor

    def to_json(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "fecha_inicio": str(self.fecha_inicio),
            "fecha_fin": str(self.fecha_fin),
            "tipo_descuento": self.tipo_descuento,
            "valor": float(self.valor)
        }
