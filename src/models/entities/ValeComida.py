from src.utils.DateFormat import DateFormat


class ValeComida:
    def __init__(
        self,
        id=None,
        codigo=None,
        valor=None,
        cliente_id=None,
        fecha_expiracion=None,
        usado=False
    ):
        self.id = id
        self.codigo = codigo
        self.valor = valor
        self.cliente_id = cliente_id
        self.fecha_expiracion = DateFormat.convert(fecha_expiracion)
        self.usado = usado

    def to_json(self):
        return {
            "id": self.id,
            "codigo": self.codigo,
            "valor": self.valor,
            "cliente_id": self.cliente_id,
            "fecha_expiracion": self.fecha_expiracion,
            "usado": self.usado
        }
