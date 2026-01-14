import pytest
from unittest.mock import patch, MagicMock
from flask import Flask
from src.routes.AsignacionRoutes import main as asignacion_blueprint
from src.models.AsignacionModel import AsignacionModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(asignacion_blueprint, url_prefix="/asignaciones")
    return app.test_client()


def test_get_asignaciones(client):
    mock_asignaciones = [
        {'id': 1, 'pedido_id': 101, 'preparador_id': 201, 'repartidor_id': 301},
        {'id': 2, 'pedido_id': 102, 'preparador_id': 202, 'repartidor_id': 302}
    ]

    with patch.object(AsignacionModel, 'get_asignaciones', return_value=mock_asignaciones):
        response = client.get("/asignaciones/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]['id'] == 1


def test_get_asignacion(client):
    mock_asignacion = {'id': 1, 'pedido_id': 101, 'preparador_id': 201, 'repartidor_id': 301}

    with patch.object(AsignacionModel, 'get_asignacion', return_value=mock_asignacion):
        response = client.get("/asignaciones/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data['id'] == 1


def test_create_asignacion(client):
    payload = {
        "pedido_id": 101,
        "preparador_id": 201,
        "repartidor_id": 301
    }

    mock_create = MagicMock(return_value=1)

    with patch.object(AsignacionModel, 'create_asignacion', mock_create):
        response = client.post("/asignaciones/", json=payload)
        assert response.status_code == 201
        data = response.get_json()
        assert data['pedido_id'] == 101
        mock_create.assert_called_once()


def test_delete_asignacion(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(AsignacionModel, 'delete_asignacion', mock_delete):
        response = client.delete("/asignaciones/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data['message'] == "Asignación eliminada"
        mock_delete.assert_called_once()
