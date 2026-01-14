from src.database.db import get_connection
from src.models.entities.Cliente import Cliente


class ClienteModel:

    @classmethod
    def get_clientes(cls):
        try:
            connection = get_connection()
            clientes = []

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, email, direccion, telefono FROM cliente"
                )
                rows = cursor.fetchall()

                for row in rows:
                    clientes.append(Cliente(*row).to_json())
            return clientes
        except Exception as ex:
            raise Exception(f"Error al obtener clientes: {ex}") from ex

    @classmethod
    def get_cliente(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, nombre, email, direccion, telefono "
                    "FROM cliente WHERE id = %s",
                    (id,)
                )
                row = cursor.fetchone()

            return Cliente(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(f"Error al obtener cliente {id}: {ex}") from ex

    @classmethod
    def create_cliente(cls, cliente):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute(
                """
                INSERT INTO cliente (nombre, email, direccion, telefono)
                VALUES (%s, %s, %s, %s)
                """,
                (cliente.nombre, cliente.email, cliente.direccion, cliente.telefono)
                )
                connection.commit()
                return cursor.rowcount   
        except Exception as ex:
            raise Exception(f"Error al crear cliente: {ex}") from ex


    @classmethod
    def update_cliente(cls, cliente):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE cliente
                    SET nombre = %s,
                        email = %s,
                        direccion = %s,
                        telefono = %s
                    WHERE id = %s
                    """,
                    (cliente.nombre, cliente.email, cliente.direccion, cliente.telefono, cliente.id)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(f"Error al actualizar cliente {cliente.id}: {ex}") from ex

    @classmethod
    def delete_cliente(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM cliente WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(f"Error al eliminar cliente {id}: {ex}") from ex
