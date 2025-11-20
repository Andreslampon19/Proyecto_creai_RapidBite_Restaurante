from src.database.db import get_connection
from src.models.entities.Platillo import Platillos


class PlatilloModel:
    @classmethod
    def get_platillos(cls):
        try: 
            connection = get_connection() 
            platillos = []

            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, descripcion, precio FROM platillo ORDER BY nombre ASC")
                resultset = cursor.fetchall()

                for row in resultset:
                    platillo = Platillos(row[0], row[1], row[2], row[3])
                    platillos.append(platillo)

            connection.close()
            return platillos
        except Exception as ex:
            raise Exception(ex)
        
    
    @classmethod
    def get_platillo(cls, nombre):
        try: 
            connection = get_connection()
            with connection.cursor() as cursor:
                cursor.execute("SELECT id, nombre, descripcion, precio FROM platillo WHERE nombre = %s", (nombre,))
                row = cursor.fetchone()
                platillo = None
                if row is not None:
                    platillo = Platillos(row[0], row[1], row[2], row[3])
                    platillo = platillo.to_json()
                
            connection.close()
            return platillo
        except Exception as ex:
            raise Exception(ex)
        
    
    @classmethod
    def add_platillos(cls, platillo):
        try:
            Connection = get_connection()

            with Connection.cursor() as cursor:
                cursor.execute("""
                        INSERT INTO platillo(id, nombre, descripcion, precio)
                        VALUES (%s, %s, %s, %s)
                """, (platillo.id, platillo.nombre, platillo.descripcion, platillo.precio))
                affected_rows = cursor.rowcount
                Connection.commit()
            
            Connection.close()
            return affected_rows
        except Exception as ex:
            raise Exception(ex)
    
    @classmethod
    def update_platillos(cls, platillo):
        try: 
            connection = get_connection()

            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE platillos
                    SET nombre = %s, descripcion = %s, precio = %s
                    WHERE id = %s
                """, (platillo.nombre, platillo.descripcion, platillo.precio, platillo.id)) 
                affected_rows = cursor.rowcount
                connection.commit()
            
            connection.close()
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)
        
    @classmethod
    def delete_platillos(cls, platillo):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM platillos WHERE nombre = %s", (platillo.nombre,))
                    affected_rows = cursor.rowcount
                    connection.commit()
            
            return affected_rows
        except Exception as ex:
            connection.close()
            raise Exception(ex)



        

        
