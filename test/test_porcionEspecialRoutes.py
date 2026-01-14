import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.PorcionEspecial import PorcionEspecial
from src.routes.PorcionEspecialRoutes import main
from src.models.PorcionEspecialModel import PorcionEspecialModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/porciones")
    return app.test_client()


def test_get_porciones(client):
    mock_porciones = [
        PorcionEspecial(1, "Extra queso", "Porción de queso adicional", 101).to_json(),
        PorcionEspecial(2, "Salsa picante", "Porción de salsa habanero", 102).to_json(),
    ]

    with patch.object(PorcionEspecialModel, "get_porciones", return_value=mock_porciones):
        response = client.get("/porciones/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Extra queso"


def test_get_porcion(client):
    mock_porcion = PorcionEspecial(
        1, "Extra queso", "Porción de queso adicional", 101
    ).to_json()

    with patch.object(PorcionEspecialModel, "get_porcion", return_value=mock_porcion):
        response = client.get("/porciones/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Extra queso"


def test_create_porcion(client):
    nueva_porcion = PorcionEspecial(
        id=None,
        nombre="Guacamole",
        descripcion="Porción de guacamole fresco",
        platillo_id=103
    )

    mock_create = MagicMock(return_value=3)

    with patch.object(PorcionEspecialModel, "create_porcion", mock_create):
        response = client.post("/porciones/", json=nueva_porcion.to_json())
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Guacamole"
        mock_create.assert_called_once()


def test_update_porcion(client):
    updated = PorcionEspecial(
        id=1,
        nombre="Extra queso premium",
        descripcion="Porción doble",
        platillo_id=101
    )

    mock_update = MagicMock(return_value=1)

    with patch.object(PorcionEspecialModel, "update_porcion", mock_update):
        response = client.put("/porciones/1", json=updated.to_json())
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Extra queso premium"
        mock_update.assert_called_once()


def test_delete_porcion_success(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(PorcionEspecialModel, "delete_porcion", mock_delete):
        response = client.delete("/porciones/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "Porción especial eliminada" in data["message"]
        mock_delete.assert_called_once()
