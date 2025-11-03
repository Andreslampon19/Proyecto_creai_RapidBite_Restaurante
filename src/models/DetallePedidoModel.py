from src.database.db import get_connection
from src.models.entities.DetallePedido import DetallePedido

class DetallePedidoModel:
    @classmethod
    def get_detalles(cls):
        try:
            connection = get_connection()
            detalles = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, pedido_id, platillo_id, cantidad, porcion_especial_id FROM detallepedido")
                for row in cursor.fetchall():
                    detalles.append(DetallePedido(*row))

            connection.close()
            return detalles
        except Exception as ex:
            connection.close()
            raise Exception(ex)
