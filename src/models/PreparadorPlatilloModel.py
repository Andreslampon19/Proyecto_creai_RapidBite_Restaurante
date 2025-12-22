from src.database.db import get_connection
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo

class PreparadorPlatilloModel:
    @classmethod
    def get_asignaciones(cls):
        try:
            asignaciones = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, preparador_id, platillo_id FROM preparadorplatillo")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        asigncacion = (PreparadorPlatillo(row[0], row[1], row[2])).to_json()
                        asignaciones.append(asigncacion)
            return asignaciones
        except Exception as ex:
            raise Exception(ex)
    

    @classmethod
    def get_asignacion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, preparador_id, platillo_id FROM preparadorplatillo WHERE id = %s", (id,))
                    row = cursor.fetchone()
                    if row:
                        asignacion = (PreparadorPlatillo(row[0], row[1], row[2])).to_json()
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
                    INSERT INTO preparadorplatillo(preparador_id, platillo_id)
                    VALUES (%s, %s)""", 
                    (asignacion.preparador_id, asignacion.platillo_id))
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
                    cursor.execute("DELETE FROM preparadorplatillo WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            
            return affected_rows
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_preparadores_platillo(cls):
        # alias used by tests
        return cls.get_asignaciones()