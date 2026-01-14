class Promocion:
    def __init__(
        self,
        id=None,
        nombre=None,
        descripcion=None,
        fecha_inicio=None,
        fecha_fin=None,
        tipo_descuento=None,
        valor=None
    ):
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
            "fecha_inicio": str(self.fecha_inicio) if self.fecha_inicio else None,
            "fecha_fin": str(self.fecha_fin) if self.fecha_fin else None,
            "tipo_descuento": self.tipo_descuento,
            "valor": float(self.valor) if self.valor is not None else None
        }
