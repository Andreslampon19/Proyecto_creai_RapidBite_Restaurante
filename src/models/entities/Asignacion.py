class Asignacion():
    def __init__(self, id, pedido_id, preparador_id, repartidor_id):
        self.id = id
        self.pedido_id = pedido_id
        self.preparador_id = preparador_id
        self.repartidor_id = repartidor_id

    def to_json(self):
        return {
            "id": self.id,
            "pedido_id": self.pedido_id,
            "preparador_id": self.preparador_id,
            "repartidor_id": self.repartidor_id
        }
