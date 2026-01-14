import pytest
from unittest.mock import patch, MagicMock
from src.models.PromocionModel import PromocionModel
from src.models.entities.Promocion import Promocion


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    connection.commit = MagicMock()
    return connection, cursor


def test_get_promociones(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "Promo Año Nuevo", "Descuento especial", "2026-01-01", "2026-01-31", "porcentaje", 20),
        (2, "Promo Verano", "2x1 en bebidas", "2026-06-01", "2026-06-30", "cantidad", 50)
    ]

    with patch('src.models.PromocionModel.get_connection', return_value=connection):
        result = PromocionModel.get_promociones()

        assert len(result) == 2
        assert result[0]["nombre"] == "Promo Año Nuevo"
        assert result[1]["valor"] == 50


def test_get_promocion(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (
        1, "Promo Año Nuevo", "Descuento especial",
        "2026-01-01", "2026-01-31", "porcentaje", 20
    )

    with patch('src.models.PromocionModel.get_connection', return_value=connection):
        result = PromocionModel.get_promocion(1)

        assert result["id"] == 1
        assert result["tipo_descuento"] == "porcentaje"


def test_get_promocion_not_found(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = None

    with patch('src.models.PromocionModel.get_connection', return_value=connection):
        result = PromocionModel.get_promocion(999)

        assert result is None


def test_create_promocion(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 10

    promocion = Promocion(
        id=None,
        nombre="Promo Año Nuevo",
        descripcion="Descuento especial",
        fecha_inicio="2026-01-01",
        fecha_fin="2026-01-31",
        tipo_descuento="porcentaje",
        valor=20
    )

    with patch('src.models.PromocionModel.get_connection', return_value=connection):
        result = PromocionModel.create_promocion(promocion)

        assert result == 10
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_update_promocion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    promocion = Promocion(
        id=1,
        nombre="Promo Actualizada",
        descripcion="Nuevo descuento",
        fecha_inicio="2026-02-01",
        fecha_fin="2026-02-28",
        tipo_descuento="cantidad",
        valor=100
    )

    with patch('src.models.PromocionModel.get_connection', return_value=connection):
        result = PromocionModel.update_promocion(promocion)

        assert result == 1
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_delete_promocion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.PromocionModel.get_connection', return_value=connection):
        result = PromocionModel.delete_promocion(1)

        assert result == 1
        cursor.execute.assert_called_once_with(
            "DELETE FROM promocion WHERE id = %s",
            (1,)
        )
        connection.commit.assert_called_once()
