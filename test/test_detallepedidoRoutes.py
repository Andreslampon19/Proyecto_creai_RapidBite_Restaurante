import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.DetallePedido import DetallePedido
from src.routes.DetallePedidoRoutes import main
from src.models.DetallePedidoModel import DetallePedidoModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/detalles")
    return app.test_client()


def test_get_detalles(client):
    mock_detalles = [
        DetallePedido(1, 101, 201, 2, None).to_json(),
        DetallePedido(2, 102, 202, 3, None).to_json(),
    ]

    with patch.object(DetallePedidoModel, "get_detalles", return_value=mock_detalles):
        response = client.get("/detalles/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["pedido_id"] == 101


def test_get_detalle(client):
    mock_detalle = DetallePedido(1, 101, 201, 2, None).to_json()

    with patch.object(DetallePedidoModel, "get_detalle", return_value=mock_detalle):
        response = client.get("/detalles/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["pedido_id"] == 101


def test_create_detalle(client):
    nuevo_detalle = DetallePedido(
        id=None,
        pedido_id=103,
        platillo_id=203,
        cantidad=5,
        porcion_especial_id=None
    )
    mock_create = MagicMock(return_value=1)
    with patch.object(DetallePedidoModel, "create_detalle", mock_create):
        response = client.post("/detalles/", json=nuevo_detalle.to_json())
        assert response.status_code == 201
        data = response.get_json()
        assert data["platillo_id"] == 203
        mock_create.assert_called_once()


def test_delete_detalle(client):
    mock_delete = MagicMock(return_value=1)
    with patch.object(DetallePedidoModel, "delete_detalle", mock_delete):
        response = client.delete("/detalles/3")
        assert response.status_code == 200
        data = response.get_json()
        assert "Detalle eliminado" in data["message"]
        mock_delete.assert_called_once()
