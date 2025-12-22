import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.Restaurante import Restaurante
from src.routes.RestauranteRoutes import main
from src.models import RestauranteModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/restaurantes")
    return app.test_client()


def test_get_restaurantes(client):
    mock_restaurantes = [
        Restaurante("1", "Pizza Hut", "Calle 123", "555-1234", "logo.png", "youtube.com/pizzahut"),
        Restaurante("2", "Burger King", "Av. 456", "555-5678", "logo2.png", "youtube.com/burgerking"),
    ]
    with patch.object(RestauranteModel, "get_restaurantes", return_value=mock_restaurantes):
        response = client.get("/restaurantes/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Pizza Hut"


def test_get_restaurante(client):
    mock_restaurante = Restaurante("1", "Pizza Hut", "Calle 123", "555-1234", "logo.png", "youtube.com/pizzahut")
    with patch.object(RestauranteModel, "get_restaurante", return_value=mock_restaurante):
        response = client.get("/restaurantes/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Pizza Hut"


def test_create_restaurante(client):
    new_restaurante = Restaurante("3", "Tacos El Güero", "Av. México", "555-9999", "logo3.png", "youtube.com/tacos")
    mock_add = MagicMock(return_value=1)
    with patch.object(RestauranteModel, "add_restaurante", mock_add):
        response = client.post("/restaurantes/", json=new_restaurante.to_json())
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Tacos El Güero"
        mock_add.assert_called_once()


def test_delete_restaurante(client):
    mock_delete = MagicMock(return_value=1)
    with patch.object(RestauranteModel, "delete_restaurante", mock_delete):
        response = client.delete("/restaurantes/3")
        assert response.status_code in (200, 204)
        data = response.get_json()
        assert "Restaurante eliminado" in data["message"]
        mock_delete.assert_called_once()
