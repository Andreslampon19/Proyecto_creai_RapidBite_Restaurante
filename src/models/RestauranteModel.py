from src.database.db import get_connection
from src.models.entities.Restaurante import Restaurante

class RestauranteModel:
    @classmethod
    def get_restaurantes(cls):
        try:
            connection = get_connection()
            restaurantes = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, direccion, telefono, logo, canal_youtube FROM restaurante ORDER BY nombre ASC")
                for row in cursor.fetchall():
                    restaurantes.append(Restaurante(*row))

            connection.close()
            return restaurantes
        except Exception as ex:
            connection.close()
            raise Exception(ex)

    @classmethod
    def add_restaurante(cls, restaurante):
        try:
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO restaurante(nombre, direccion, telefono, logo, canal_youtube)
                    VALUES (%s, %s, %s, %s, %s)
                """, (restaurante.nombre, restaurante.direccion, restaurante.telefono, restaurante.logo, restaurante.canal_youtube))
                connection.commit()
                
            connection.close()
        except Exception as ex:
            connection.close()
            raise Exception(ex)
        
    @classmethod
    def delete_restaurantes(cls, restaurante):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM restaurante WHERE id = %s", (restaurante.id,))
                    affected_rows = cursor.rowcount
                    connection.commit()

            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)
        

        
