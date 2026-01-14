import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.routes.ValeComidaRoutes import main
from src.models.ValeComidaModel import ValeComidaModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/vales")
    return app.test_client()


def test_get_vales(client):
    mock_vales = [
        {
            "id": 1,
            "codigo": "COD123",
            "valor": 100,
            "cliente_id": 101,
            "fecha_expiracion": "2026-01-10",
            "usado": False
        },
        {
            "id": 2,
            "codigo": "COD456",
            "valor": 200,
            "cliente_id": 102,
            "fecha_expiracion": "2026-02-15",
            "usado": True
        }
    ]

    with patch.object(ValeComidaModel, "get_vales", return_value=mock_vales):
        response = client.get("/vales/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["codigo"] == "COD123"


def test_get_vale(client):
    mock_vale = {
        "id": 1,
        "codigo": "COD123",
        "valor": 100,
        "cliente_id": 101,
        "fecha_expiracion": "2026-01-10",
        "usado": False
    }

    with patch.object(ValeComidaModel, "get_vale", return_value=mock_vale):
        response = client.get("/vales/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["codigo"] == "COD123"




def test_create_vale(client):
    new_vale = {
        "codigo": "COD789",
        "valor": 150,
        "cliente_id": 103,
        "fecha_expiracion": "2026-03-01",
        "usado": False
    }
    mock_create = MagicMock(return_value=3)
    with patch.object(ValeComidaModel, "create_vale", mock_create):
        response = client.post("/vales/", json=new_vale)
        assert response.status_code == 201
        data = response.get_json()
        assert data["codigo"] == "COD789"
        mock_create.assert_called_once()


def test_update_vale(client):
    updated = {
        "codigo": "COD999",
        "valor": 300,
        "cliente_id": 105,
        "fecha_expiracion": "2026-05-01",
        "usado": True
    }
    mock_update = MagicMock(return_value=1)
    with patch.object(ValeComidaModel, "update_vale", mock_update):
        response = client.put("/vales/1", json=updated)
        assert response.status_code == 200
        data = response.get_json()
        assert data["codigo"] == "COD999"
        mock_update.assert_called_once()



def test_delete_vale(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(ValeComidaModel, "delete_vale", mock_delete):
        response = client.delete("/vales/1")
        assert response.status_code == 200
        assert response.get_json() == {}
        mock_delete.assert_called_once()
