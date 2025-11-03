from src.database.db import get_connection
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo

class PreparadorPlatilloModel:
    @classmethod
    def get_all(cls):
        try:
            connection = get_connection()
            asignaciones = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, preparador_id, platillo_id FROM preparadorplatillo")
                for row in cursor.fetchall():
                    asignaciones.append(PreparadorPlatillo(*row))

            connection.close()
            return asignaciones
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def add(cls, asignacion):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO preparadorplatillo(preparador_id, platillo_id)
                    VALUES (%s, %s)
                """, (asignacion.preparador_id, asignacion.platillo_id))
                connection.commit()
            connection.close()
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def delete(cls, id):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM preparadorplatillo WHERE id = %s", (id,))
                affected_rows = cursor.rowcount
                connection.commit()
            connection.close()
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)