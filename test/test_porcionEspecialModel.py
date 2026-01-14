import pytest
from unittest.mock import patch, MagicMock
from src.models.PorcionEspecialModel import PorcionEspecialModel
from src.models.entities.PorcionEspecial import PorcionEspecial


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor


def test_get_porciones(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "Extra queso", "Porción de queso adicional", 101),
        (2, "Salsa picante", "Porción de salsa habanero", 102)
    ]

    with patch('src.models.PorcionEspecialModel.get_connection', return_value=connection):
        result = PorcionEspecialModel.get_porciones()

        assert len(result) == 2
        assert result[0]["nombre"] == "Extra queso"


def test_get_porcion(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (
        1, "Extra queso", "Porción de queso adicional", 101
    )

    with patch('src.models.PorcionEspecialModel.get_connection', return_value=connection):
        result = PorcionEspecialModel.get_porcion(1)

        assert result["id"] == 1
        assert result["nombre"] == "Extra queso"


def test_create_porcion(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 1

    porcion = PorcionEspecial(
        id=None,
        nombre="Extra queso",
        descripcion="Porción de queso adicional",
        platillo_id=101
    )

    with patch('src.models.PorcionEspecialModel.get_connection', return_value=connection):
        result = PorcionEspecialModel.create_porcion(porcion)

        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_porcion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.PorcionEspecialModel.get_connection', return_value=connection):
        result = PorcionEspecialModel.delete_porcion(1)

        assert result == 1
        cursor.execute.assert_called_once()
