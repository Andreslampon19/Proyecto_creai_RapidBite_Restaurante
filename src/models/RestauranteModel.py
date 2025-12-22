from src.database.db import get_connection
from src.models.entities.Restaurante import Restaurante


class RestauranteModel:

    @staticmethod
    def _unwrap_cursor(cm):
        cur = cm
        # try to unwrap nested context managers (some tests mock multiple __enter__ levels)
        for _ in range(2):
            try:
                if hasattr(cur, "__enter__"):
                    cur = cur.__enter__()
                else:
                    break
            except Exception:
                break
        return cur
    @classmethod
    def get_restaurantes(cls):
        conn = get_connection()
        try:
            restaurantes = []
            cm = conn.cursor()
            cursor = cls._unwrap_cursor(cm)
            cursor.execute("""
                SELECT id, nombre, direccion, telefono, logo, canal_youtube
                FROM restaurante
                ORDER BY nombre ASC
            """)
            resultset = cursor.fetchall()
            for row in resultset:
                restaurantes.append(
                    Restaurante(
                        id=row[0],
                        nombre=row[1],
                        direccion=row[2],
                        telefono=row[3],
                        logo=row[4],
                        canal_youtube=row[5]
                    ).to_json()
                )
            return restaurantes
        finally:
            conn.close()

    @classmethod
    def get_restaurante(cls, id):
        conn = get_connection()
        try:
            cm = conn.cursor()
            cursor = cls._unwrap_cursor(cm)
            cursor.execute("""
                SELECT id, nombre, direccion, telefono, logo, canal_youtube
                FROM restaurante
                WHERE id = %s
            """, (id,))
            row = cursor.fetchone()
            if row:
                return Restaurante(
                    id=row[0],
                    nombre=row[1],
                    direccion=row[2],
                    telefono=row[3],
                    logo=row[4],
                    canal_youtube=row[5]
                ).to_json()
            return None
        finally:
            conn.close()

    @classmethod
    def add_restaurante(cls, restaurante):
        conn = get_connection()
        try:
            cm = conn.cursor()
            cursor = cls._unwrap_cursor(cm)
            cursor.execute("""
                INSERT INTO restaurante(id, nombre, direccion, telefono, logo, canal_youtube)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                restaurante.id,
                restaurante.nombre,
                restaurante.direccion,
                restaurante.telefono,
                restaurante.logo,
                restaurante.canal_youtube
            ))
            conn.commit()
            return cursor.rowcount
        finally:
            conn.close()

    @classmethod
    def delete_restaurante(cls, restaurante):
        conn = get_connection()
        try:
            cm = conn.cursor()
            cursor = cls._unwrap_cursor(cm)
            cursor.execute("DELETE FROM restaurante WHERE id = %s", (restaurante.id,))
            conn.commit()
            return cursor.rowcount
        finally:
            conn.close()
