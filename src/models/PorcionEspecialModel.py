from src.database.db import get_connection
from src.models.entities.PorcionEspecial import PorcionEspecial


class PorcionEspecialModel:

    @classmethod
    def get_porciones(cls):
        try:
            porciones = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, descripcion, platillo_id FROM porcionespecial"
                )
                rows = cursor.fetchall()

                for row in rows:
                    porciones.append(PorcionEspecial(*row).to_json())

            return porciones

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_porcion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, descripcion, platillo_id FROM porcionespecial WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

            return PorcionEspecial(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_porcion(cls, porcion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO porcionespecial (nombre, descripcion, platillo_id)
                    VALUES (%s, %s, %s)
                    """,
                    (porcion.nombre, porcion.descripcion, porcion.platillo_id)
                )
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_porcion(cls, porcion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE porcionespecial
                    SET nombre = %s,
                        descripcion = %s,
                        platillo_id = %s
                    WHERE id = %s
                    """,
                    (porcion.nombre, porcion.descripcion, porcion.platillo_id, porcion.id)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_porcion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM porcionespecial WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
