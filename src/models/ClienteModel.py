from src.database.db import get_connection
from src.models.entities.Clientes import Cliente

class ClienteModel:
    @classmethod
    def get_clientes(cls):
        try:
            connection = get_connection()
            clientes = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, email, direccion, telefono FROM cliente ORDER BY nombre ASC")
                resultset = cursor.fetchall()

                for row in resultset:
                    cliente = Cliente(row[0], row[1], row[2], row[3], row[4])
                    clientes.append(cliente)

            connection.close()
            return clientes
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def get_cliente(cls, nombre):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, email, direccion, telefono FROM cliente WHERE nombre = %s", (nombre,))
                row = cursor.fetchone()
                cliente = None
                if row is not None:
                    cliente = Cliente(row[0], row[1], row[2], row[3], row[4])
                    cliente = cliente.to_json()

            connection.close()
            return cliente
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def add_cliente(cls, cliente):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO cliente(nombre, email, direccion, telefono)
                    VALUES (%s, %s, %s, %s)
                """, (cliente.nombre, cliente.email, cliente.direccion, cliente.telefono))
                affected_rows = cursor.rowcount
                connection.commit()

            connection.close()
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def update_cliente(cls, cliente):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE cliente
                    SET email = %s, direccion = %s, telefono = %s
                    WHERE nombre = %s
                """, (cliente.email, cliente.direccion, cliente.telefono, cliente.nombre))
                affected_rows = cursor.rowcount
                connection.commit()

            connection.close()
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def delete_cliente(cls, cliente):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM cliente WHERE nombre = %s", (cliente.nombre,))
                affected_rows = cursor.rowcount
                connection.commit()

            connection.close()
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)
