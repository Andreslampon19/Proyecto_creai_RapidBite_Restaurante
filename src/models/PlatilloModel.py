from src.database.db import get_connection
from src.models.entities.Platillo import Platillos


class PlatilloModel:
    @classmethod
    def get_platillos(cls):
        try: 
            platillos = []
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, descripcion, precio FROM platillo ORDER BY nombre ASC")
                    resultset = cursor.fetchall()
                    for row in resultset:
                        platillo = Platillos(row[0], row[1], row[2], row[3]).to_json()
                        platillos.append(platillo)

            return platillos
        except Exception as ex:
            raise Exception(ex)
        
    
    @classmethod
    def get_platillo(cls, id):
        try: 
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT id, nombre, descripcion, precio FROM platillo WHERE id = %s", (id,))
                    row = cursor.fetchone()
                if row:
                    platillo = Platillos(row[0], row[1], row[2], row[3]).to_json()
                    return platillo
            return None
        except Exception as ex:
            raise Exception(ex)
        


   
        
    @classmethod
    def add_platillos(cls, platillo):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    INSERT INTO platillo(nombre, descripcion, precio)
                    VALUES (%s, %s, %s)""", 
                (platillo.nombre, platillo.descripcion, platillo.precio))
                affected_rows = cursor.rowcount
                connection.commit()

            return affected_rows
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def update_platillos(cls, platillo):
        try: 
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                    UPDATE platillos
                    SET nombre = %s, 
                        descripcion = %s, 
                        precio = %s
                    WHERE id = %s""", 
                    (platillo.nombre, platillo.descripcion, platillo.precio, platillo.id)) 
                    affected_rows = cursor.rowcount
                    connection.commit()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  

    @classmethod
    def delete_platillos(cls, platillo):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM platillo WHERE id = %s", (platillo.id,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)



        

        
