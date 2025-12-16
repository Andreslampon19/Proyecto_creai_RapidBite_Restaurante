from src.database.db import get_connection
from src.models.entities.Asignacion import Asignacion

class AsignacionModel:
    @classmethod
    def get_asignaciones(cls):
        try:
            asignaciones = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, pedido_id, preparador_id, repartidor_id FROM asignacion")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        asignaciones.append(Asignacion(*row))
            return asignaciones
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def get_asignacion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, pedido_id, preparador_id, repartidor_id FROM asignacion "
                    "WHERE id = %s", (id,))
                    row = cursor.fetchone()
                    if row:
                       asignacion = Asignacion(row[0], row[1], row[2], row[3]).to_json()
                       return asignacion     
            return None        
        except Exception as ex:
            raise Exception(ex)  

    @classmethod
    def add_asignacion(cls, asignacion):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO asignacion (pedido_id, preparador_id, repartidor_id)
                    VALUES (%s, %s, %s)
                    """, (asignacion.pedido_id, asignacion.preparador_id, asignacion.repartidor_id))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def delete_asignacion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM asignacion WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)