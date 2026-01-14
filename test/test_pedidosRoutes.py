import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.Pedido import Pedido
from src.routes.PedidoRoutes import main
from src.models.PedidoModel import PedidoModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/pedidos")
    return app.test_client()


def test_get_pedidos(client):
    mock_pedidos = [
        Pedido(1, 101, "2026-01-01", "2026-01-05", "pendiente", "tarjeta").to_json(),
        Pedido(2, 102, "2026-01-02", "2026-01-06", "entregado", "efectivo").to_json(),
    ]

    with patch.object(PedidoModel, "get_pedidos", return_value=mock_pedidos):
        response = client.get("/pedidos/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["cliente_id"] == 101


def test_get_pedido(client):
    mock_pedido = Pedido(1, 101, "2026-01-01", "2026-01-05", "pendiente", "tarjeta").to_json()

    with patch.object(PedidoModel, "get_pedido", return_value=mock_pedido):
        response = client.get("/pedidos/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["estado"] == "pendiente"


def test_create_pedido(client):
    new_pedido = Pedido(
        id=None,
        cliente_id=103,
        fecha_pedido="2026-01-03",
        fecha_entrega="2026-01-07",
        estado="pendiente",
        tipo_pago="tarjeta"
    )

    mock_create = MagicMock(return_value=3)

    with patch.object(PedidoModel, "create_pedido", mock_create):
        response = client.post("/pedidos/", json=new_pedido.to_json())
        assert response.status_code == 201
        data = response.get_json()
        assert data["cliente_id"] == 103
        mock_create.assert_called_once()


def test_update_pedido(client):
    updated_pedido = Pedido(
        id=1,
        cliente_id=101,
        fecha_pedido="2026-01-01",
        fecha_entrega="2026-01-05",
        estado="entregado",
        tipo_pago="tarjeta"
    )

    mock_update = MagicMock(return_value=1)

    with patch.object(PedidoModel, "update_pedido", mock_update):
        response = client.put("/pedidos/1", json=updated_pedido.to_json())
        assert response.status_code == 200
        data = response.get_json()
        assert data["estado"] == "entregado"
        mock_update.assert_called_once()


def test_delete_pedido(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(PedidoModel, "delete_pedido", mock_delete):
        response = client.delete("/pedidos/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "Pedido eliminado" in data["message"]
        mock_delete.assert_called_once()
