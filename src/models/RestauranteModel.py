from src.database.db import get_connection
from src.models.entities.Restaurante import Restaurante


class RestauranteModel:

    @classmethod
    def get_restaurantes(cls):
        try:
            restaurantes = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, direccion, telefono, logo, canal_youtube FROM restaurante"
                )
                rows = cursor.fetchall()

                for row in rows:
                    restaurantes.append(Restaurante(*row).to_json())

            return restaurantes

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_restaurante(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, nombre, direccion, telefono, logo, canal_youtube
                    FROM restaurante
                    WHERE id = %s
                    """,
                    (id,)
                )
                row = cursor.fetchone()

            return Restaurante(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_restaurante(cls, restaurante):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO restaurante (nombre, direccion, telefono, logo, canal_youtube)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        restaurante.nombre,
                        restaurante.direccion,
                        restaurante.telefono,
                        restaurante.logo,
                        restaurante.canal_youtube
                    )
                )
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_restaurante(cls, restaurante):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE restaurante
                    SET nombre = %s,
                        direccion = %s,
                        telefono = %s,
                        logo = %s,
                        canal_youtube = %s
                    WHERE id = %s
                    """,
                    (
                        restaurante.nombre,
                        restaurante.direccion,
                        restaurante.telefono,
                        restaurante.logo,
                        restaurante.canal_youtube,
                        restaurante.id
                    )
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_restaurante(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM restaurante WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
