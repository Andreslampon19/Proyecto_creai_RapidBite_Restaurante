

class ClientePromocion:
    def __init__(self, id, cliente_id, promocion_id, usado=False):
        self.id = id
        self.cliente_id = cliente_id
        self.promocion_id = promocion_id
        self.usado = usado

    def to_json(self):
        return {
            "id": self.id,
            "cliente_id": self.cliente_id,
            "promocion_id": self.promocion_id,
            "usado": self.usado
        }

