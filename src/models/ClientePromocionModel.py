
from src.database.db import get_connection
from src.models.entities.ClientePromocion import ClientePromocion

class ClientePromocionModel:
    @classmethod
    def get_cliente_promociones(cls, cliente_id):
        try:
            connection = get_connection()
            promociones = []

            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, cliente_id, promocion_id, usado
                    FROM cliente_promocion
                    WHERE cliente_id = %s
                """, (cliente_id,))
                for row in cursor.fetchall():
                    promociones.append(ClientePromocion(*row))

            connection.close()
            return promociones
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def marcar_usado(cls, id_promocion_cliente):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE cliente_promocion SET usado = TRUE WHERE id = %s
                """, (id_promocion_cliente,))
                connection.commit()
            connection.close()
        except Exception as ex:
            connection.close()
            raise Exception(ex)
