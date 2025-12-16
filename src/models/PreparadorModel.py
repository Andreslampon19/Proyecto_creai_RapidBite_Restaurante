from src.database.db import get_connection
from src.models.entities.Preparador import Preparador

class PreparadorModel:
    @classmethod
    def get_preparadores(cls):
        try:            
            preparadores = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, rol FROM preparador")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        preparador = (Preparador(row[0], row[1], row[2])).to_json()
                        preparadores.append(preparador)
            return (preparadores)
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def get_preparador(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, rol FROM preparador WHERE id = %s", (id,))
                    row = cursor.fetchone()
                    if row:
                        preparador = (Preparador(row[0], row[1], row[2])).to_json()
                        return preparador
            return None
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def add_preparador(cls, preparador):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                    "INSERT INTO preparador (nombre, rol) VALUES (%s, %s)",
                    (preparador.nombre, preparador.rol))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows        
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def delete_preparador(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM preparador WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
            