import pytest
from unittest.mock import patch, MagicMock
from src.models.ClienteModel import ClienteModel
from src.models.entities.Cliente import Cliente


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor


def test_get_clientes(mock_connection):
    connection, cursor = mock_connection

    # CORRECTO: fetchall se llama directamente sobre cursor
    cursor.fetchall.return_value = [
        (1, "Juan Pérez", "juan@example.com", "Calle Falsa 123", "555-1234"),
        (2, "Ana López", "ana@example.com", "Av. Siempre Viva 742", "555-5678")
    ]

    with patch('src.models.ClienteModel.get_connection', return_value=connection):
        result = ClienteModel.get_clientes()

        assert len(result) == 2
        assert result[0]['email'] == "juan@example.com"
        assert result[1]['email'] == "ana@example.com"


def test_get_cliente(mock_connection):
    connection, cursor = mock_connection

    # CORRECTO: get_cliente usa fetchone()
    cursor.fetchone.return_value = (
        1, "Juan Pérez", "juan@example.com", "Calle Falsa 123", "555-1234"
    )

    with patch('src.models.ClienteModel.get_connection', return_value=connection):
        result = ClienteModel.get_cliente(1)

        assert result['email'] == "juan@example.com"


def test_create_cliente(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    cliente = Cliente(
        id=1,
        nombre="Juan Pérez",
        email="juan@example.com",
        direccion="Calle Falsa 123",
        telefono="555-1234"
    )

    with patch('src.models.ClienteModel.get_connection', return_value=connection):
        result = ClienteModel.create_cliente(cliente)

        assert result == 1
        cursor.execute.assert_called_once()


def test_update_cliente(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    cliente = Cliente(
        1, "Juan Pérez", "juan@example.com", "Calle Falsa 123", "555-1234"
    )

    with patch('src.models.ClienteModel.get_connection', return_value=connection):
        result = ClienteModel.update_cliente(cliente)

        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_cliente(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.ClienteModel.get_connection', return_value=connection):
        result = ClienteModel.delete_cliente(1)

        assert result == 1
        cursor.execute.assert_called_once()
