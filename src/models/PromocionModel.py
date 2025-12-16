
from src.database.db import get_connection
from src.models.entities.Promocion import Promocion

class PromocionModel:
    @classmethod
    def get_promociones(cls):
        try:
            promociones = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    SELECT id, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor
                    FROM promocion ORDER BY fecha_inicio DESC""")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        promocion = Promocion(row[0], row[1], row[2], row[3], row[4], row[5], row[6]).to_json()
                        promociones.append(promocion)
            return promociones
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def get_promocion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    SELECT id, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor
                    FROM promocion WHERE id = %s""", (id,))
                    row = cursor.fetchone()
                    if row:
                        promocion = Promocion(row[0], row[1], row[2], row[3], row[4], row[5], row[6]).to_json()
                        return promocion
            return None
        except Exception as ex:
            raise Exception(ex)



    @classmethod
    def add_promocion(cls, promocion):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO promocion(nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor)
                    VALUES (%s, %s, %s, %s, %s, %s)""", 
                    (
                    promocion.nombre,
                    promocion.descripcion,
                    promocion.fecha_inicio,
                    promocion.fecha_fin,
                    promocion.tipo_descuento,
                    promocion.valor
                    ))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def delete_promocion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM promocion WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
