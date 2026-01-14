from src.database.db import get_connection
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo


class PreparadorPlatilloModel:

    @classmethod
    def get_asignaciones(cls):
        try:
            asignaciones = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, preparador_id, platillo_id FROM preparadorplatillo"
                )
                rows = cursor.fetchall()

                for row in rows:
                    asignaciones.append(PreparadorPlatillo(*row).to_json())

            return asignaciones

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_asignacion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, preparador_id, platillo_id FROM preparadorplatillo WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

            return PreparadorPlatillo(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_asignacion(cls, asignacion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO preparadorplatillo (preparador_id, platillo_id)
                    VALUES (%s, %s)
                    """,
                    (asignacion.preparador_id, asignacion.platillo_id)
                )
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_asignacion(cls, asignacion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE preparadorplatillo
                    SET preparador_id = %s,
                        platillo_id = %s
                    WHERE id = %s
                    """,
                    (asignacion.preparador_id, asignacion.platillo_id, asignacion.id)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_asignacion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM preparadorplatillo WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
