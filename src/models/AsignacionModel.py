from src.database.db import get_connection
from src.models.entities.Asignacion import Asignacion

class AsignacionModel:
    @classmethod
    def get_asignaciones(cls):
        try:
            connection = get_connection()
            asignaciones = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, pedido_id, preparador_id, repartidor_id FROM asignacion")
                for row in cursor.fetchall():
                    asignaciones.append(Asignacion(*row))

            connection.close()
            return asignaciones
        except Exception as ex:
            connection.close()
            raise Exception(ex)
