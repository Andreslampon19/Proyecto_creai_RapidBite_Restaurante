from src.database.db import get_connection
from src.models.entities.Pedido import Pedido


class PedidoModel:

    @classmethod
    def get_pedidos(cls):
        connection = get_connection()
        pedidos = []

        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago
                FROM pedido
                ORDER BY fecha_pedido DESC
                """
            )
            rows = cursor.fetchall()

            for row in rows:
                pedidos.append(Pedido(*row).to_json())

        return pedidos

    @classmethod
    def get_pedido(cls, id):
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago
                FROM pedido
                WHERE id = %s
                """,
                (id,)
            )
            row = cursor.fetchone()

        return Pedido(*row).to_json() if row else None

    @classmethod
    def create_pedido(cls, pedido):
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO pedido (cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    pedido.cliente_id,
                    pedido.fecha_pedido,
                    pedido.fecha_entrega,
                    pedido.estado,
                    pedido.tipo_pago
                )
            )
            connection.commit()
            return cursor.lastrowid

    @classmethod
    def update_pedido(cls, pedido):
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE pedido
                SET fecha_entrega = %s,
                    estado = %s,
                    tipo_pago = %s
                WHERE id = %s
                """,
                (
                    pedido.fecha_entrega,
                    pedido.estado,
                    pedido.tipo_pago,
                    pedido.id
                )
            )
            affected_rows = cursor.rowcount
            connection.commit()

        return affected_rows

    @classmethod
    def delete_pedido(cls, id):
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM pedido WHERE id = %s", (id,))
            affected_rows = cursor.rowcount
            connection.commit()

        return affected_rows
