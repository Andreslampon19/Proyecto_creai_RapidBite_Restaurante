from src.database.db import get_connection
from src.models.entities.Restaurante import Restaurante

class RestauranteModel:
    @classmethod
    def get_restaurantes(cls):
        try:
            restaurantes = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, direccion, telefono, logo, canal_youtube FROM restaurante ORDER BY nombre ASC")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        restaurante = Restaurante(row[0], row[1], row[2], row[3], row[4], row[5]).to_json()
                        restaurantes.append(restaurante)
            return restaurantes
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_restaurante(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, direccion, telefono, logo, canal_youtube FROM restaurante WHERE id = %s", (id,))
                    row = cursor.fetchone()
                if row:
                    restaurante = Restaurante(row[0], row[1], row[2], row[3], row[4], row[5]).to_json()
                    return restaurante
            return None
        except Exception as ex:
            raise Exception(ex)




    @classmethod
    def add_restaurante(cls, restaurante):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO restaurante(id, nombre, direccion, telefono, logo, canal_youtube)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """, 
                    (restaurante.id, 
                    restaurante.nombre, restaurante.direccion,
                    restaurante.telefono, restaurante.logo, 
                    restaurante.canal_youtube))
                affected_rows = cursor.rowcount
                connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)

        
    @classmethod
    def delete_restaurante(cls, restaurante):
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
        

        
