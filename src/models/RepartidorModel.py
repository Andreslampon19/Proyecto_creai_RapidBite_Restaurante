from src.database.db import get_connection
from src.models.entities.Repartidor import Repartidor

class RepartidorModel:
    @classmethod
    def get_repartidores(cls):
        try:
            connection = get_connection()
            repartidores = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, telefono, vehiculo FROM repartidor")
                for row in cursor.fetchall():
                    repartidores.append(Repartidor(*row))

            connection.close()
            return repartidores
        except Exception as ex:
            connection.close()
            raise Exception(ex)
