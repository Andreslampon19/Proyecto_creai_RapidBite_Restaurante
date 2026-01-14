import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo
from src.routes.PreparadorPlatilloRoutes import main
from src.models.PreparadorPlatilloModel import PreparadorPlatilloModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/preparadorplatillo")
    return app.test_client()


def test_get_asignaciones(client):
    mock_asignaciones = [
        {"id": 1, "preparador_id": 101, "platillo_id": 201},
        {"id": 2, "preparador_id": 102, "platillo_id": 202},
    ]

    with patch.object(PreparadorPlatilloModel, "get_asignaciones", return_value=mock_asignaciones):
        response = client.get("/preparadorplatillo/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["preparador_id"] == 101


def test_get_asignacion(client):
    mock_asignacion = {"id": 1, "preparador_id": 101, "platillo_id": 201}

    with patch.object(PreparadorPlatilloModel, "get_asignacion", return_value=mock_asignacion):
        response = client.get("/preparadorplatillo/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["platillo_id"] == 201


def test_create_asignacion(client):
    new_asignacion = {
        "preparador_id": 101,
        "platillo_id": 201
    }

    mock_create = MagicMock(return_value=5)

    with patch.object(PreparadorPlatilloModel, "create_asignacion", mock_create):
        response = client.post("/preparadorplatillo/", json=new_asignacion)
        assert response.status_code == 201
        data = response.get_json()
        assert data["preparador_id"] == 101
        assert data["platillo_id"] == 201
        mock_create.assert_called_once()


def test_update_asignacion(client):
    updated = {
        "preparador_id": 150,
        "platillo_id": 250
    }

    mock_update = MagicMock(return_value=1)

    with patch.object(PreparadorPlatilloModel, "update_asignacion", mock_update):
        response = client.put("/preparadorplatillo/1", json=updated)
        assert response.status_code == 200
        data = response.get_json()
        assert data["preparador_id"] == 150
        assert data["platillo_id"] == 250
        mock_update.assert_called_once()


def test_delete_asignacion(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(PreparadorPlatilloModel, "delete_asignacion", mock_delete):
        response = client.delete("/preparadorplatillo/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "Asignación eliminada" in data["message"]
        mock_delete.assert_called_once()
