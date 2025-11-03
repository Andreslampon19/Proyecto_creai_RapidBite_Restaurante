from src.database.db import get_connection
from src.models.entities.Preparador import Preparador

class PreparadorModel:
    @classmethod
    def get_preparadores(cls):
        try:
            connection = get_connection()
            preparadores = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, rol FROM preparador")
                for row in cursor.fetchall():
                    preparadores.append(Preparador(*row))

            connection.close()
            return preparadores
        except Exception as ex:
            connection.close()
            raise Exception(ex)
