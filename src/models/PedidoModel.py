from src.database.db import get_connection
from src.models.entities.Pedido import Pedido

class PedidoModel:
    @classmethod
    def get_pedidos(cls):
        try:
            pedidos = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        SELECT id, cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago
                        FROM pedido ORDER BY fecha_pedido DESC
                    """)
                    resultset = cursor.fetchall()
                    for row in resultset:
                        pedido = Pedido(row[0], row[1], row[2], row[3], row[4], row[5]).to_json()
                        pedidos.append(pedido)
            return pedidos
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_pedido(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    SELECT id, cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago
                    FROM pedido WHERE id = %s""", (id,))
                    row = cursor.fetchone()
                if row:
                    pedido = Pedido(row[0], row[1], row[2], row[3], row[4], row[5]).to_json()
                    return pedido
            return pedido
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def add_pedido(cls, pedido):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO pedido(cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago)
                    VALUES (%s, %s, %s, %s, %s)""", 
                    (pedido.cliente_id, pedido.fecha_pedido, pedido.fecha_entrega, pedido.estado, pedido.tipo_pago))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_pedido(cls, pedido):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    UPDATE pedido
                    SET fecha_entrega = %s, 
                        estado = %s, 
                        tipo_pago = %s
                    WHERE id = %s""", 
                    (pedido.fecha_entrega, pedido.estado, pedido.tipo_pago, pedido.id))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_pedido(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM pedido WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
