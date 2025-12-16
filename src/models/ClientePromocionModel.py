
from src.database.db import get_connection
from src.models.entities.ClientePromocion import ClientePromocion

class ClientePromocionModel:
    @classmethod
    def get_cliente_promociones(cls, cliente_id):
        try:
            cliente_promociones = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        SELECT id, cliente_id, promocion_id, usado
                        FROM clientepromocion
                        WHERE cliente_id = %s
                        """, (cliente_id,))
                    
                    resultset = cursor.fetchall()
                    for row in resultset:
                        promocion = ClientePromocion(row[0], row[1], row[2], row[3]).to_json()
                        cliente_promociones.append(promocion)
            
            return cliente_promociones
        except Exception as ex:
            raise Exception(ex)


    @classmethod
    def get_cliente_promocion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        SELECT id, cliente_id, promocion_id, usado 
                        FROM clientepromocion 
                        WHERE id = %s
                    """, (id,))
                    row = cursor.fetchone()
                    if row:
                        cliente_promocion = ClientePromocion(row[0], row[1], row[2], row[3]).to_json()
                        return cliente_promocion
            return None
        except Exception as ex:
            raise Exception(ex)
        


    @classmethod
    def marcar_usado(cls, id_promocion_cliente):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        UPDATE clientepromocion SET usado = TRUE WHERE id = %s
                """, (id_promocion_cliente,))
                connection.commit()
            return cursor.rowcount
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def add_cliente_promocion(cls, cliente_promocion):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO clientepromocion (cliente_id, promocion_id, usado)
                    VALUES (%s, %s, %s)
                    """, (cliente_promocion.cliente_id, cliente_promocion.promocion_id, cliente_promocion.usado))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def delete_cliente_promocion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM clientepromocion WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)