from src.database.db import get_connection
from src.models.entities.ClientePromocion import ClientePromocion


class ClientePromocionModel:

    @classmethod
    def get_cliente_promociones(cls, cliente_id):
        try:
            connection = get_connection()
            promociones = []

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, cliente_id, promocion_id, usado
                    FROM clientepromocion
                    WHERE cliente_id = %s
                    """,
                    (cliente_id,)
                )
                rows = cursor.fetchall()

                for row in rows:
                    promociones.append(ClientePromocion(*row).to_json())

            return promociones

        except Exception as ex:
            raise Exception(f"Error al obtener promociones del cliente {cliente_id}: {ex}") from ex

    @classmethod
    def get_cliente_promocion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, cliente_id, promocion_id, usado
                    FROM clientepromocion
                    WHERE id = %s
                    """,
                    (id,)
                )
                row = cursor.fetchone()

            return ClientePromocion(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(f"Error al obtener cliente_promocion {id}: {ex}") from ex

    @classmethod
    def create_cliente_promocion(cls, cliente_promocion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO clientepromocion (cliente_id, promocion_id, usado)
                    VALUES (%s, %s, %s)
                    """,
                    (
                        cliente_promocion.cliente_id,
                        cliente_promocion.promocion_id,
                        cliente_promocion.usado
                    )
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(f"Error al crear cliente_promocion: {ex}") from ex

    @classmethod
    def marcar_usado(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE clientepromocion
                    SET usado = TRUE
                    WHERE id = %s
                    """,
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(f"Error al marcar como usado {id}: {ex}") from ex

    @classmethod
    def delete_cliente_promocion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM clientepromocion WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(f"Error al eliminar cliente_promocion {id}: {ex}") from ex
