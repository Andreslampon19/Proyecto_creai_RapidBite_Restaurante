
from src.database.db import get_connection
from src.models.entities.Promocion import Promocion

class PromocionModel:
    @classmethod
    def get_promociones(cls):
        try:
            connection = get_connection()
            promociones = []

            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor
                    FROM promocion ORDER BY fecha_inicio DESC
                """)
                for row in cursor.fetchall():
                    promociones.append(Promocion(*row))

            connection.close()
            return promociones
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def add_promocion(cls, promocion):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO promocion(nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (
                    promocion.nombre,
                    promocion.descripcion,
                    promocion.fecha_inicio,
                    promocion.fecha_fin,
                    promocion.tipo_descuento,
                    promocion.valor
                ))
                connection.commit()
            connection.close()
        except Exception as ex:
            connection.close()
            raise Exception(ex)
