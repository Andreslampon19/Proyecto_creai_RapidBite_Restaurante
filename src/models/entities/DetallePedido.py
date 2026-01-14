class DetallePedido:
    def __init__(self, id=None, pedido_id=None, platillo_id=None, cantidad=None, porcion_especial_id=None):
        self.id = id
        self.pedido_id = pedido_id
        self.platillo_id = platillo_id
        self.cantidad = cantidad
        self.porcion_especial_id = porcion_especial_id

    def to_json(self):
        return {
            "id": self.id,
            "pedido_id": self.pedido_id,
            "platillo_id": self.platillo_id,
            "cantidad": self.cantidad,
            "porcion_especial_id": self.porcion_especial_id
        }
