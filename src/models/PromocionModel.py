from src.database.db import get_connection
from src.models.entities.Promocion import Promocion


class PromocionModel:

    @classmethod
    def get_promociones(cls):
        try:
            promociones = []
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor
                    FROM promocion
                    ORDER BY fecha_inicio DESC
                """)
                rows = cursor.fetchall()

                for row in rows:
                    promociones.append(Promocion(*row).to_json())

            return promociones

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_promocion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor
                    FROM promocion
                    WHERE id = %s
                """, (id,))
                row = cursor.fetchone()

            return Promocion(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_promocion(cls, promocion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO promocion (nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor)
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
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_promocion(cls, promocion):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE promocion
                    SET nombre = %s,
                        descripcion = %s,
                        fecha_inicio = %s,
                        fecha_fin = %s,
                        tipo_descuento = %s,
                        valor = %s
                    WHERE id = %s
                """, (
                    promocion.nombre,
                    promocion.descripcion,
                    promocion.fecha_inicio,
                    promocion.fecha_fin,
                    promocion.tipo_descuento,
                    promocion.valor,
                    promocion.id
                ))
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_promocion(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM promocion WHERE id = %s",
                    (id,)
                )
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
