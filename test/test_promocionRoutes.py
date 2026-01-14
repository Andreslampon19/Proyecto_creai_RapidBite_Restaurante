import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from src.routes.PromocionRoutes import main
from src.models.PromocionModel import PromocionModel


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(main, url_prefix="/promociones")
    return app.test_client()


def test_get_promociones(client):
    mock_promociones = [
        {
            "id": 1,
            "nombre": "Promo Año Nuevo",
            "descripcion": "Descuento 20%",
            "fecha_inicio": "2026-01-01",
            "fecha_fin": "2026-01-10",
            "tipo_descuento": "porcentaje",
            "valor": 20
        },
        {
            "id": 2,
            "nombre": "Promo Verano",
            "descripcion": "2x1 en bebidas",
            "fecha_inicio": "2026-06-01",
            "fecha_fin": "2026-06-30",
            "tipo_descuento": "cantidad",
            "valor": 1
        }
    ]

    with patch.object(PromocionModel, "get_promociones", return_value=mock_promociones):
        response = client.get("/promociones/")
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 2
        assert data[0]["nombre"] == "Promo Año Nuevo"


def test_get_promocion(client):
    mock_promocion = {
        "id": 1,
        "nombre": "Promo Año Nuevo",
        "descripcion": "Descuento 20%",
        "fecha_inicio": "2026-01-01",
        "fecha_fin": "2026-01-10",
        "tipo_descuento": "porcentaje",
        "valor": 20
    }

    with patch.object(PromocionModel, "get_promocion", return_value=mock_promocion):
        response = client.get("/promociones/1")
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Promo Año Nuevo"


def test_create_promocion(client):
    new_promocion = {
        "nombre": "Promo Invierno",
        "descripcion": "Descuento 15%",
        "fecha_inicio": "2026-12-01",
        "fecha_fin": "2026-12-31",
        "tipo_descuento": "porcentaje",
        "valor": 15
    }

    mock_create = MagicMock(return_value=3)

    with patch.object(PromocionModel, "create_promocion", mock_create):
        response = client.post("/promociones/", json=new_promocion)
        assert response.status_code == 201
        data = response.get_json()
        assert data["nombre"] == "Promo Invierno"
        mock_create.assert_called_once()


def test_update_promocion(client):
    updated = {
        "nombre": "Promo Actualizada",
        "descripcion": "Nuevo descuento",
        "fecha_inicio": "2026-02-01",
        "fecha_fin": "2026-02-28",
        "tipo_descuento": "cantidad",
        "valor": 100
    }

    mock_update = MagicMock(return_value=1)

    with patch.object(PromocionModel, "update_promocion", mock_update):
        response = client.put("/promociones/1", json=updated)
        assert response.status_code == 200
        data = response.get_json()
        assert data["nombre"] == "Promo Actualizada"
        mock_update.assert_called_once()


def test_delete_promocion(client):
    mock_delete = MagicMock(return_value=1)

    with patch.object(PromocionModel, "delete_promocion", mock_delete):
        response = client.delete("/promociones/1")
        assert response.status_code == 200
        data = response.get_json()
        assert "Promoción eliminada" in data["message"]
        mock_delete.assert_called_once()
