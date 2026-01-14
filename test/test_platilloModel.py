import pytest
from unittest.mock import patch, MagicMock
from src.models.PlatilloModel import PlatilloModel
from src.models.entities.Platillo import Platillo


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor


def test_get_platillos(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "Tacos", "Tacos de carne asada", 50.0),
        (2, "Enchiladas", "Enchiladas verdes", 70.0)
    ]

    with patch('src.models.PlatilloModel.get_connection', return_value=connection):
        result = PlatilloModel.get_platillos()

        assert len(result) == 2
        assert result[0]['nombre'] == "Tacos"


def test_get_platillo(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (
        1, "Tacos", "Tacos de carne asada", 50.0
    )

    with patch('src.models.PlatilloModel.get_connection', return_value=connection):
        result = PlatilloModel.get_platillo(1)

        assert result['id'] == 1
        assert result['descripcion'] == "Tacos de carne asada"


def test_create_platillo(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 1

    platillo = Platillo(
        id=None,
        nombre="Tacos",
        descripcion="Tacos de carne asada",
        precio=50.0
    )

    with patch('src.models.PlatilloModel.get_connection', return_value=connection):
        result = PlatilloModel.create_platillo(platillo)

        assert result == 1
        cursor.execute.assert_called_once()


def test_update_platillo(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    platillo = Platillo(
        id=1,
        nombre="Tacos",
        descripcion="Tacos al pastor",
        precio=55.0
    )

    with patch('src.models.PlatilloModel.get_connection', return_value=connection):
        result = PlatilloModel.update_platillo(platillo)

        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_platillo(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.PlatilloModel.get_connection', return_value=connection):
        result = PlatilloModel.delete_platillo(1)

        assert result == 1
        cursor.execute.assert_called_once()
