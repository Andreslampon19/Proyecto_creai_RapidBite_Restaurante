import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.Preparador import Preparador
from src.routes.PreparadorRoutes import main
from src.models.PreparadorModel import PreparadorModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/preparadores")
    return app.test_client()


def test_get_preparadores(client):
    mock_preparadores = [
        Preparador(1, "Carlos", "Chef").to_json(),
        Preparador(2, "Ana", "Sous-chef").to_json(),
    ]

    with patch.object(PreparadorModel, "get_preparadores", return_value=mock_preparadores):
        response = client.get("/preparadores/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Carlos"


def test_get_preparador(client):
    mock_preparador = Preparador(1, "Carlos", "Chef").to_json()

    with patch.object(PreparadorModel, "get_preparador", return_value=mock_preparador):
        response = client.get("/preparadores/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["rol"] == "Chef"


def test_create_preparador(client):
    new_preparador = {
        "nombre": "Luis",
        "rol": "Chef pastelero"
    }

    mock_create = MagicMock(return_value=3)

    with patch.object(PreparadorModel, "create_preparador", mock_create):
        response = client.post("/preparadores/", json=new_preparador)
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Luis"
        mock_create.assert_called_once()


def test_update_preparador(client):
    updated = Preparador(
        id=1,
        nombre="Carlos Actualizado",
        rol="Chef Senior"
    ).to_json()

    mock_update = MagicMock(return_value=1)

    with patch.object(PreparadorModel, "update_preparador", mock_update):
        response = client.put("/preparadores/1", json=updated)
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Carlos Actualizado"
        mock_update.assert_called_once()


def test_delete_preparador(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(PreparadorModel, "delete_preparador", mock_delete):
        response = client.delete("/preparadores/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "eliminado" in data["message"]
        mock_delete.assert_called_once()
