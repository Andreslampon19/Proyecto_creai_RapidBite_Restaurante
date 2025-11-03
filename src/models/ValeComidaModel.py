from src.database.db import get_connection
from src.models.entities.ValeComida import ValeComida

class ValeComidaModel:
    @classmethod
    def get_vales(cls):
        try:
            connection = get_connection()
            vales = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, codigo, valor, cliente_id, fecha_expiracion, usado FROM valecomida")
                for row in cursor.fetchall():
                    vales.append(ValeComida(*row))

            connection.close()
            return vales
        except Exception as ex:
            connection.close()
            raise Exception(ex)
        
    

    @classmethod
    def add_vales(cls, vale):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                INSERT INTO vales (id, valor, cliente_id, fecha_expiracion) 
                    VALUES (%s, %s, %s, %s)
                """, (vale.id, vale.valor, vale.cliente_id, vale.fecha_expiracion))
            affected_rows = cursor.rowcount
            connection.commit()

            connection.close()
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)
    
    @classmethod
    def delete_vales(cls, vale):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM vales where id = %s", (vale.id))
                    affected_rows = cursor.rowcount
                    connection.commit()
                
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)        
