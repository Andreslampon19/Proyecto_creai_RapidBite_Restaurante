from src.database.db import get_connection
from src.models.entities.Preparador import Preparador


class PreparadorModel:

    @classmethod
    def get_preparadores(cls):
        try:
            preparadores = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, rol FROM preparador")
                rows = cursor.fetchall()

                for row in rows:
                    preparadores.append(Preparador(*row).to_json())

            return preparadores

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_preparador(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, rol FROM preparador WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

            return Preparador(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_preparador(cls, preparador):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO preparador (nombre, rol) VALUES (%s, %s)",
                    (preparador.nombre, preparador.rol)
                )
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_preparador(cls, preparador):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE preparador
                    SET nombre = %s,
                        rol = %s
                    WHERE id = %s
                    """,
                    (preparador.nombre, preparador.rol, preparador.id)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_preparador(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM preparador WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
