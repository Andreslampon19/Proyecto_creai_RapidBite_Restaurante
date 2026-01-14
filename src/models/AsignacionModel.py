from src.database.db import get_connection
from src.models.entities.Asignacion import Asignacion


class AsignacionModel:

    @classmethod
    def get_asignaciones(cls):
        try:
            connection = get_connection()
            asignaciones = []

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, pedido_id, preparador_id, repartidor_id FROM asignacion"
                )
                rows = cursor.fetchall()

                for row in rows:
                    asignaciones.append(Asignacion(*row))

            return asignaciones

        except Exception as ex:
            raise Exception(f"Error al obtener asignaciones: {ex}") from ex

    @classmethod
    def get_asignacion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, pedido_id, preparador_id, repartidor_id "
                    "FROM asignacion WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

                if row:
                    return Asignacion(*row).to_json()

            return None

        except Exception as ex:
            raise Exception(f"Error al obtener asignación {id}: {ex}") from ex

    @classmethod
    def create_asignacion(cls, asignacion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO asignacion (pedido_id, preparador_id, repartidor_id)
                    VALUES (%s, %s, %s)
                    """,
                    (asignacion.pedido_id, asignacion.preparador_id, asignacion.repartidor_id)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(f"Error al crear asignación: {ex}") from ex

    @classmethod
    def delete_asignacion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM asignacion WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(f"Error al eliminar asignación {id}: {ex}") from ex
