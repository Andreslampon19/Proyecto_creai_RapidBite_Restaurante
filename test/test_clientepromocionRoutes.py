import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.ClientePromocion import ClientePromocion
from src.routes.ClientePromocionRoutes import main
from src.models.ClientePromocionModel import ClientePromocionModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/cliente_promociones")
    return app.test_client()


def test_get_cliente_promociones(client):
    mock_promociones = [
        ClientePromocion(1, 101, 201, False).to_json(),
        ClientePromocion(2, 101, 202, True).to_json(),
    ]
    with patch.object(ClientePromocionModel, "get_cliente_promociones", return_value=mock_promociones):
        response = client.get("/cliente_promociones/?cliente_id=101")
        assert response.status_code == 200

        data = response.get_json()
        assert len(data) == 2
        assert data[0]["cliente_id"] == 101


def test_get_cliente_promocion(client):
    mock_promocion = ClientePromocion(1, 101, 201, False).to_json()

    with patch.object(ClientePromocionModel, "get_cliente_promocion", return_value=mock_promocion):
        response = client.get("/cliente_promociones/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["id"] == 1


def test_create_cliente_promocion(client):
    nueva = ClientePromocion(None, 103, 203, False)
    mock_create = MagicMock(return_value=3)
    with patch.object(ClientePromocionModel, "create_cliente_promocion", mock_create):
        response = client.post("/cliente_promociones/", json=nueva.to_json())
        assert response.status_code == 201
        data = response.get_json()
        assert data["cliente_id"] == 103
        mock_create.assert_called_once()


def test_update_cliente_promocion(client):
    mock_update = MagicMock(return_value=1)

    with patch.object(ClientePromocionModel, "marcar_usado", mock_update):
        response = client.put("/cliente_promociones/1")
        assert response.status_code == 200
        mock_update.assert_called_once()



def test_delete_cliente_promocion(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(ClientePromocionModel, "delete_cliente_promocion", mock_delete):
        response = client.delete("/cliente_promociones/1")
        assert response.status_code == 200
        mock_delete.assert_called_once()
