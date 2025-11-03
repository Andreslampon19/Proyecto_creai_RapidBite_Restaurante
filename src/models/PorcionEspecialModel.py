from src.database.db import get_connection
from src.models.entities.PorcionEspecial import PorcionEspecial

class PorcionEspecialModel:
    @classmethod
    def get_porciones(cls):
        try:
            connection = get_connection()
            porciones = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, descripcion, platillo_id FROM porcionespecial")
                for row in cursor.fetchall():
                    porciones.append(PorcionEspecial(*row))

            connection.close()
            return porciones
        except Exception as ex:
            connection.close()
            raise Exception(ex)
