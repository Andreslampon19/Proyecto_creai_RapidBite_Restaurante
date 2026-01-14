import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.routes.RepartidorRoutes import main
from src.models.RepartidorModel import RepartidorModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/repartidores")
    return app.test_client()


def test_get_repartidores(client):
    mock_repartidores = [
        {"id": 1, "nombre": "Juan", "telefono": "555-1111", "vehiculo": "Moto"},
        {"id": 2, "nombre": "Ana", "telefono": "555-2222", "vehiculo": "Bicicleta"},
    ]

    with patch.object(RepartidorModel, "get_repartidores", return_value=mock_repartidores):
        response = client.get("/repartidores/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Juan"


def test_get_repartidor(client):
    mock_repartidor = {
        "id": 1,
        "nombre": "Juan",
        "telefono": "555-1111",
        "vehiculo": "Moto"
    }

    with patch.object(RepartidorModel, "get_repartidor", return_value=mock_repartidor):
        response = client.get("/repartidores/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["vehiculo"] == "Moto"


def test_create_repartidor(client):
    new_repartidor = {
        "nombre": "Pedro",
        "telefono": "555-3333",
        "vehiculo": "Auto"
    }

    mock_create = MagicMock(return_value=3)

    with patch.object(RepartidorModel, "create_repartidor", mock_create):
        response = client.post("/repartidores/", json=new_repartidor)
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Pedro"
        mock_create.assert_called_once()


def test_update_repartidor(client):
    updated = {
        "nombre": "Juan Actualizado",
        "telefono": "555-9999",
        "vehiculo": "Auto"
    }

    mock_update = MagicMock(return_value=1)

    with patch.object(RepartidorModel, "update_repartidor", mock_update):
        response = client.put("/repartidores/1", json=updated)
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Juan Actualizado"
        mock_update.assert_called_once()


def test_delete_repartidor(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(RepartidorModel, "delete_repartidor", mock_delete):
        response = client.delete("/repartidores/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "Repartidor eliminado" in data["message"]
        mock_delete.assert_called_once()
