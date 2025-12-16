from src.database.db import get_connection
from src.models.entities.Repartidor import Repartidor

class RepartidorModel:
    @classmethod
    def get_repartidores(cls):
        try:
            repartidores = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, telefono, vehiculo FROM repartidor")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        repartidor = Repartidor(row[0], row[1], row[2], row[3]).to_json()
                        repartidores.append(repartidor)
            return repartidores
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_repartidor(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, telefono, vehiculo FROM repartidor WHERE id = %s", (id,))
                    row = cursor.fetchone()
                    if row:
                        repartidor = Repartidor(row[0], row[1], row[2], row[3]).to_json()
                        return repartidor
            return None
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def add_repartidor(cls, repartidor):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO repartidor(nombre, telefono, vehiculo)
                    VALUES (%s, %s, %s)""", 
                    (
                    repartidor.nombre,
                    repartidor.telefono,
                    repartidor.vehiculo
                    ))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def delete_repartidor(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM repartidor WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        