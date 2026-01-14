import pytest
from unittest.mock import patch, MagicMock
from src.models.PedidoModel import PedidoModel
from src.models.entities.Pedido import Pedido


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor


def test_get_pedidos(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, 101, "2026-01-01", "2026-01-05", "pendiente", "tarjeta"),
        (2, 102, "2026-01-02", "2026-01-06", "entregado", "efectivo")
    ]

    with patch('src.models.PedidoModel.get_connection', return_value=connection):
        result = PedidoModel.get_pedidos()

        assert len(result) == 2
        assert result[0]['cliente_id'] == 101
        assert result[1]['estado'] == "entregado"


def test_get_pedido(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (
        1, 101, "2026-01-01", "2026-01-05", "pendiente", "tarjeta"
    )

    with patch('src.models.PedidoModel.get_connection', return_value=connection):
        result = PedidoModel.get_pedido(1)

        assert result['id'] == 1
        assert result['tipo_pago'] == "tarjeta"


def test_create_pedido(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 1

    pedido = Pedido(
        id=None,
        cliente_id=101,
        fecha_pedido="2026-01-01",
        fecha_entrega="2026-01-05",
        estado="pendiente",
        tipo_pago="tarjeta"
    )

    with patch('src.models.PedidoModel.get_connection', return_value=connection):
        result = PedidoModel.create_pedido(pedido)

        assert result == 1
        cursor.execute.assert_called_once()


def test_update_pedido(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    pedido = Pedido(
        id=1,
        cliente_id=101,
        fecha_pedido="2026-01-01",
        fecha_entrega="2026-01-07",
        estado="entregado",
        tipo_pago="efectivo"
    )

    with patch('src.models.PedidoModel.get_connection', return_value=connection):
        result = PedidoModel.update_pedido(pedido)

        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_pedido(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.PedidoModel.get_connection', return_value=connection):
        result = PedidoModel.delete_pedido(1)
        assert result == 1
        cursor.execute.assert_called_once()
