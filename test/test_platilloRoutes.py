import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.Platillo import Platillo
from src.routes.PlatilloRoutes import main
from src.models.PlatilloModel import PlatilloModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/platillos")
    return app.test_client()


def test_get_platillos(client):
    mock_platillos = [
        Platillo(1, "Pizza", "Con queso extra", 120).to_json(),
        Platillo(2, "Hamburguesa", "Con papas", 90).to_json(),
    ]

    with patch.object(PlatilloModel, "get_platillos", return_value=mock_platillos):
        response = client.get("/platillos/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Pizza"


def test_get_platillo(client):
    mock_platillo = Platillo(1, "Pizza", "Con queso extra", 120).to_json()

    with patch.object(PlatilloModel, "get_platillo", return_value=mock_platillo):
        response = client.get("/platillos/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Pizza"


def test_create_platillo(client):
    new_platillo = Platillo(
        id=None,
        nombre="Tacos",
        descripcion="Con salsa verde",
        precio=50
    )

    mock_create = MagicMock(return_value=1)

    with patch.object(PlatilloModel, "create_platillo", mock_create):
        response = client.post("/platillos/", json=new_platillo.to_json())
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Tacos"
        mock_create.assert_called_once()


def test_update_platillo_success(client):
    updated_platillo = Platillo(
        id=1,
        nombre="Pizza Actualizada",
        descripcion="Con orégano",
        precio=130
    )

    mock_update = MagicMock(return_value=1)

    with patch.object(PlatilloModel, "update_platillo", mock_update):
        response = client.put("/platillos/1", json=updated_platillo.to_json())
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Pizza Actualizada"
        mock_update.assert_called_once()


def test_delete_platillo(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(PlatilloModel, "delete_platillo", mock_delete):
        response = client.delete("/platillos/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "Platillo eliminado" in data["message"]
        mock_delete.assert_called_once()
