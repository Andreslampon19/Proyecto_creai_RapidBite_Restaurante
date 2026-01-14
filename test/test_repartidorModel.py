import pytest
from unittest.mock import patch, MagicMock
from src.models.RepartidorModel import RepartidorModel
from src.models.entities.Repartidor import Repartidor


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    connection.commit = MagicMock()
    return connection, cursor


def test_get_repartidores(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "Carlos", "555-1234", "Moto"),
        (2, "Ana", "555-5678", "Bicicleta")
    ]

    with patch('src.models.RepartidorModel.get_connection', return_value=connection):
        result = RepartidorModel.get_repartidores()

        assert len(result) == 2
        assert result[0]["nombre"] == "Carlos"
        assert result[1]["vehiculo"] == "Bicicleta"


def test_get_repartidor(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (1, "Carlos", "555-1234", "Moto")

    with patch('src.models.RepartidorModel.get_connection', return_value=connection):
        result = RepartidorModel.get_repartidor(1)

        assert result["id"] == 1
        assert result["telefono"] == "555-1234"


def test_get_repartidor_not_found(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = None

    with patch('src.models.RepartidorModel.get_connection', return_value=connection):
        result = RepartidorModel.get_repartidor(999)

        assert result is None


def test_create_repartidor(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 10

    repartidor = Repartidor(
        id=None,
        nombre="Carlos",
        telefono="555-1234",
        vehiculo="Moto"
    )

    with patch('src.models.RepartidorModel.get_connection', return_value=connection):
        result = RepartidorModel.create_repartidor(repartidor)

        assert result == 10
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_update_repartidor(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    repartidor = Repartidor(
        id=1,
        nombre="Carlos Actualizado",
        telefono="555-9999",
        vehiculo="Auto"
    )

    with patch('src.models.RepartidorModel.get_connection', return_value=connection):
        result = RepartidorModel.update_repartidor(repartidor)

        assert result == 1
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_delete_repartidor(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.RepartidorModel.get_connection', return_value=connection):
        result = RepartidorModel.delete_repartidor(1)

        assert result == 1
        cursor.execute.assert_called_once_with(
            "DELETE FROM repartidor WHERE id = %s",
            (1,)
        )
        connection.commit.assert_called_once()
