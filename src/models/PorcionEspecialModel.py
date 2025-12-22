from src.database.db import get_connection
from src.models.entities.PorcionEspecial import PorcionEspecial

class PorcionEspecialModel:
    @classmethod
    def get_porciones(cls):
        try:
            porciones = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, descripcion, platillo_id FROM porcionespecial")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        porciones.append(PorcionEspecial(row[0], row[1], row[2], row[3]))
            return porciones
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def get_porcion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, descripcion, platillo_id FROM porcionespecial WHERE id = %s", (id,))
                    row = cursor.fetchone()
                    if row:
                        porcion = PorcionEspecial(row[0], row[1], row[2], row[3]).to_json()
                        return porcion
            return None
        except Exception as ex:
            raise Exception(ex)
    
    @classmethod
    def add_porcion(cls, porcion):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO porcionespecial (nombre, descripcion, platillo_id) 
                    VALUES (%s, %s, %s)""",
                    (porcion.nombre, porcion.descripcion, porcion.platillo_id))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
        
    @classmethod
    def delete_porcion(cls, id):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM porcionespecial WHERE id = %s", (id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_porciones_especiales(cls):
        # alias used by tests
        return cls.get_porciones()