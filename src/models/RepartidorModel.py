from src.database.db import get_connection
from src.models.entities.Repartidor import Repartidor


class RepartidorModel:

    @classmethod
    def get_repartidores(cls):
        try:
            repartidores = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, telefono, vehiculo FROM repartidor")
                rows = cursor.fetchall()

                for row in rows:
                    repartidores.append(Repartidor(*row).to_json())

            return repartidores

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_repartidor(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, telefono, vehiculo FROM repartidor WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

            return Repartidor(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_repartidor(cls, repartidor):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO repartidor (nombre, telefono, vehiculo)
                    VALUES (%s, %s, %s)
                    """,
                    (repartidor.nombre, repartidor.telefono, repartidor.vehiculo)
                )
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_repartidor(cls, repartidor):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE repartidor
                    SET nombre = %s,
                        telefono = %s,
                        vehiculo = %s
                    WHERE id = %s
                    """,
                    (repartidor.nombre, repartidor.telefono, repartidor.vehiculo, repartidor.id)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_repartidor(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM repartidor WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
