import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.models.entities.Cliente import Cliente
from src.routes.ClienteRoutes import main
from src.models.ClienteModel import ClienteModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/clientes")
    return app.test_client()


def test_get_clientes(client):
    mock_clientes = [
        Cliente(1, "Juan", "juan@mail.com", "Calle 123", "555-1111").to_json(),
        Cliente(2, "Ana", "ana@mail.com", "Av. 456", "555-2222").to_json(),
    ]

    with patch.object(ClienteModel, "get_clientes", return_value=mock_clientes):
        response = client.get("/clientes/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Juan"


def test_get_cliente(client):
    mock_cliente = Cliente(1, "Juan", "juan@mail.com", "Calle 123", "555-1111").to_json()

    with patch.object(ClienteModel, "get_cliente", return_value=mock_cliente):
        response = client.get("/clientes/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Juan"


def test_create_cliente(client):
    new_cliente = Cliente(None, "Pedro", "pedro@mail.com", "Av. México", "555-3333")

    mock_create = MagicMock(return_value=1)

    with patch.object(ClienteModel, "create_cliente", mock_create):
        response = client.post("/clientes/", json=new_cliente.to_json())
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Pedro"
        mock_create.assert_called_once()


def test_update_cliente(client):
    updated_cliente = Cliente(1, "Juan Actualizado", "juan@mail.com", "Nueva Calle", "555-9999")

    mock_update = MagicMock(return_value=1)

    with patch.object(ClienteModel, "update_cliente", mock_update):
        response = client.put("/clientes/1", json=updated_cliente.to_json())
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Juan Actualizado"
        mock_update.assert_called_once()


def test_delete_cliente(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(ClienteModel, "delete_cliente", mock_delete):
        response = client.delete("/clientes/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "Cliente eliminado" in data["message"]
        mock_delete.assert_called_once()
