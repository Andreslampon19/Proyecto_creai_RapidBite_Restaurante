from src.utils.DateFormat import DateFormat


class Pedido:
    def __init__(
        self,
        id=None,
        cliente_id=None,
        fecha_pedido=None,
        fecha_entrega=None,
        estado=None,
        tipo_pago=None
    ):
        self.id = id
        self.cliente_id = cliente_id
        self.fecha_pedido = DateFormat.convert(fecha_pedido)
        self.fecha_entrega = DateFormat.convert(fecha_entrega)
        self.estado = estado
        self.tipo_pago = tipo_pago

    def to_json(self):
        return {
            "id": self.id,
            "cliente_id": self.cliente_id,
            "fecha_pedido": self.fecha_pedido,
            "fecha_entrega": self.fecha_entrega,
            "estado": self.estado,
            "tipo_pago": self.tipo_pago
        }
