from src.database.db import get_connection
from src.models.entities.Clientes import Cliente

class ClienteModel:
    @classmethod
    def get_clientes(cls):
        try:
            clientes = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, email, direccion, telefono FROM cliente")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        cliente = Cliente(row[0], row[1], row[2], row[3], row[4]).to_json()
                        clientes.append(cliente)
            return clientes
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def get_cliente(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                    "SELECT id, nombre, email, direccion, telefono FROM cliente WHERE id = %s", (id,))
                    row = cursor.fetchone()
                if row:
                    cliente = Cliente(row[0], row[1], row[2], row[3], row[4]).to_json()
                    return cliente   
            return None
        except Exception as ex:
            raise Exception(ex)


    @classmethod
    def add_cliente(cls, cliente):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO cliente (nombre, email, direccion, telefono)
                    VALUES (%s, %s, %s)
                    """, (cliente.nombre, cliente.email, cliente.direccion, cliente.telefono))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        

    @classmethod
    def update_cliente(cls, cliente):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    UPDATE cliente
                    SET nombre = %s,
                        email = %s,
                        direccion = %s,
                        telefono = %s
                    WHERE id = %s
                    """, (cliente.nombre, cliente.email, cliente.direccion, cliente.telefono, cliente.id))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        


    @classmethod
    def delete_cliente(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM cliente WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        