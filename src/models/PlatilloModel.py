from src.database.db import get_connection
from src.models.entities.Platillo import Platillo


class PlatilloModel:

    @classmethod
    def get_platillos(cls):
        try:
            platillos = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, descripcion, precio FROM platillo ORDER BY nombre ASC"
                )
                rows = cursor.fetchall()

                for row in rows:
                    platillos.append(Platillo(*row).to_json())

            return platillos

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_platillo(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, descripcion, precio FROM platillo WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

            return Platillo(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_platillo(cls, platillo):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO platillo (nombre, descripcion, precio)
                    VALUES (%s, %s, %s)
                    """,
                    (platillo.nombre, platillo.descripcion, platillo.precio)
                )
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_platillo(cls, platillo):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE platillo
                    SET nombre = %s,
                        descripcion = %s,
                        precio = %s
                    WHERE id = %s
                    """,
                    (platillo.nombre, platillo.descripcion, platillo.precio, platillo.id)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_platillo(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM platillo WHERE id = %s", (id,))
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
