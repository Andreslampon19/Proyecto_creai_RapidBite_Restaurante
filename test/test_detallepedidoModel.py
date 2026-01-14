import pytest
from unittest.mock import patch, MagicMock
from src.models.DetallePedidoModel import DetallePedidoModel
from src.models.entities.DetallePedido import DetallePedido


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor


def test_get_detalles(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, 1001, 2001, 2, None),
        (2, 1002, 2002, 1, 3001)
    ]

    with patch('src.models.DetallePedidoModel.get_connection', return_value=connection):
        result = DetallePedidoModel.get_detalles()

        assert len(result) == 2
        assert isinstance(result[0], dict)
        assert result[0]['pedido_id'] == 1001
        assert result[1]['porcion_especial_id'] == 3001


def test_get_detalle(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (1, 1001, 2001, 2, None)

    with patch('src.models.DetallePedidoModel.get_connection', return_value=connection):
        result = DetallePedidoModel.get_detalle(1)

        assert result['id'] == 1
        assert result['cantidad'] == 2


def test_create_detalle(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 1

    detalle = DetallePedido(
        id=None,
        pedido_id=1001,
        platillo_id=2001,
        cantidad=2,
        porcion_especial_id=None
    )

    with patch('src.models.DetallePedidoModel.get_connection', return_value=connection):
        result = DetallePedidoModel.create_detalle(detalle)

        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_detalle(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1
    with patch('src.models.DetallePedidoModel.get_connection', return_value=connection):
        result = DetallePedidoModel.delete_detalle(1)

        assert result == 1
        cursor.execute.assert_called_once()
