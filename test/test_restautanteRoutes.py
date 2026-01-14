import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.routes.RestauranteRoutes import main
from src.models.RestauranteModel import RestauranteModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/restaurantes")
    return app.test_client()


def test_get_restaurantes(client):
    mock_restaurantes = [
        {
            "id": 1,
            "nombre": "Pizza Hut",
            "direccion": "Calle 123",
            "telefono": "555-1234",
            "logo": "logo.png",
            "canal_youtube": "youtube.com/pizzahut"
        },
        {
            "id": 2,
            "nombre": "Burger King",
            "direccion": "Av. 456",
            "telefono": "555-5678",
            "logo": "logo2.png",
            "canal_youtube": "youtube.com/burgerking"
        }
    ]

    with patch.object(RestauranteModel, "get_restaurantes", return_value=mock_restaurantes):
        response = client.get("/restaurantes/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Pizza Hut"


def test_get_restaurante(client):
    mock_restaurante = {
        "id": 1,
        "nombre": "Pizza Hut",
        "direccion": "Calle 123",
        "telefono": "555-1234",
        "logo": "logo.png",
        "canal_youtube": "youtube.com/pizzahut"
    }

    with patch.object(RestauranteModel, "get_restaurante", return_value=mock_restaurante):
        response = client.get("/restaurantes/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Pizza Hut"


def test_create_restaurante(client):
    new_restaurante = {
        "nombre": "Tacos El Güero",
        "direccion": "Av. México",
        "telefono": "555-9999",
        "logo": "logo3.png",
        "canal_youtube": "youtube.com/tacos"
    }

    mock_create = MagicMock(return_value=3)

    with patch.object(RestauranteModel, "create_restaurante", mock_create):
        response = client.post("/restaurantes/", json=new_restaurante)
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Tacos El Güero"
        mock_create.assert_called_once()


def test_update_restaurante(client):
    updated = {
        "nombre": "Pizza Hut Actualizado",
        "direccion": "Calle Nueva",
        "telefono": "555-0000",
        "logo": "nuevo_logo.png",
        "canal_youtube": "youtube.com/pizzahutnuevo"
    }

    mock_update = MagicMock(return_value=1)

    with patch.object(RestauranteModel, "update_restaurante", mock_update):
        response = client.put("/restaurantes/1", json=updated)
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Pizza Hut Actualizado"
        mock_update.assert_called_once()


def test_delete_restaurante(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(RestauranteModel, "delete_restaurante", mock_delete):
        response = client.delete("/restaurantes/3")
        assert response.status_code == 200
        data = response.get_json()
        assert "Restaurante eliminado" in data["message"]
        mock_delete.assert_called_once()
