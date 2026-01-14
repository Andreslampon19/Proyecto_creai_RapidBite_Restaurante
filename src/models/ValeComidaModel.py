from src.database.db import get_connection
from src.models.entities.ValeComida import ValeComida


class ValeComidaModel:

    @classmethod
    def get_vales(cls):
        try:
            vales = []
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, codigo, valor, cliente_id, fecha_expiracion, usado
                    FROM valecomida
                """)
                rows = cursor.fetchall()
                for row in rows:
                    vales.append(ValeComida(*row).to_json())

            return vales
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_vale(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, codigo, valor, cliente_id, fecha_expiracion, usado
                    FROM valecomida
                    WHERE id = %s
                """, (id,))
                row = cursor.fetchone()

            return ValeComida(*row).to_json() if row else None

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def create_vale(cls, vale):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO valecomida (codigo, valor, cliente_id, fecha_expiracion, usado)
                    VALUES (%s, %s, %s, %s, %s)
                """, (
                    vale.codigo,
                    vale.valor,
                    vale.cliente_id,
                    vale.fecha_expiracion,
                    vale.usado
                ))
                connection.commit()
                return cursor.lastrowid

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_vale(cls, vale):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE valecomida
                    SET codigo = %s,
                        valor = %s,
                        cliente_id = %s,
                        fecha_expiracion = %s,
                        usado = %s
                    WHERE id = %s
                """, (
                    vale.codigo,
                    vale.valor,
                    vale.cliente_id,
                    vale.fecha_expiracion,
                    vale.usado,
                    vale.id
                ))
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_vale(cls, id):
        try:
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM valecomida WHERE id = %s", (id,))
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows

        except Exception as ex:
            raise Exception(ex)
