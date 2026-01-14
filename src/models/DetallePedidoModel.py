from src.database.db import get_connection
from src.models.entities.DetallePedido import DetallePedido


class DetallePedidoModel:

    @classmethod
    def get_detalles(cls):
        try:
            detalles = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, pedido_id, platillo_id, cantidad, porcion_especial_id "
                    "FROM detallepedido"
                )
                rows = cursor.fetchall()

                for row in rows:
                    detalles.append(DetallePedido(*row).to_json())

            return detalles

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_detalle(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, pedido_id, platillo_id, cantidad, porcion_especial_id "
                    "FROM detallepedido WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

            return DetallePedido(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_detalle(cls, detalle):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO detallepedido (pedido_id, platillo_id, cantidad, porcion_especial_id)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (detalle.pedido_id, detalle.platillo_id, detalle.cantidad, detalle.porcion_especial_id)
                )
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_detalle(cls, detalle):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE detallepedido
                    SET pedido_id = %s,
                        platillo_id = %s,
                        cantidad = %s,
                        porcion_especial_id = %s
                    WHERE id = %s
                    """,
                    (
                        detalle.pedido_id,
                        detalle.platillo_id,
                        detalle.cantidad,
                        detalle.porcion_especial_id,
                        detalle.id
                    )
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_detalle(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM detallepedido WHERE id = %s", (id,))
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
