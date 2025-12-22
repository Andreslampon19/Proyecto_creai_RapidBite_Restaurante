from src.database.db import get_connection
from src.models.entities.DetallePedido import DetallePedido

class DetallePedidoModel:
    @classmethod
    def get_detalles(cls):
        try:
            detalles = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, pedido_id, platillo_id, cantidad, porcion_especial_id FROM detallepedido")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        detalles = DetallePedido(row[0], row[1], row[2], row[3], row[4])
                        detalles.append(detalles)
            return detalles
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_detalles_pedidos(cls):
        # alias used by tests
        return cls.get_detalles()


    @classmethod
    def get_detalle(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, pedido_id, platillo_id, cantidad, porcion_especial_id FROM detallepedido WHERE id = %s", (id,))
                row = cursor.fetchone()
                if row:
                    detalle = DetallePedido(row[0], row[1], row[2], row[3], row[4]).to_json()
                    return detalle
                
            return None
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def create_detalle(cls, detalle):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO detallepedido (pedido_id, platillo_id, cantidad, porcion_especial_id) VALUES (%s, %s, %s, %s)",
                        (detalle.pedido_id, detalle.platillo_id, detalle.cantidad, detalle.porcion_especial_id)
                    )
                    connection.commit()
                    return cursor.lastrowid
        except Exception as ex:
            raise Exception(ex)
    
    @classmethod
    def delete_detalle(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM detallepedido WHERE id = %s", (id,))
                    connection.commit()
                    return cursor.rowcount
        except Exception as ex:
            raise Exception(ex)

