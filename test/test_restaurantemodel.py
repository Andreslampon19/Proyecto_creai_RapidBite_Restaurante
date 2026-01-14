import pytest
from unittest.mock import MagicMock, patch
from src.models.entities.Restaurante import Restaurante
from src.models.RestauranteModel import RestauranteModel


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    connection.commit = MagicMock()
    return connection, cursor


def test_get_restaurantes(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "Pizza Hut", "Calle 123", "555-1234", "logo.png", "youtube.com/pizzahut"),
        (2, "Burger King", "Av. 456", "555-5678", "logo2.png", "youtube.com/burgerking"),
    ]

    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.get_restaurantes()

        assert len(result) == 2
        assert result[0]["nombre"] == "Pizza Hut"


def test_get_restaurante(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (
        1, "Pizza Hut", "Calle 123", "555-1234", "logo.png", "youtube.com/pizzahut"
    )

    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.get_restaurante(1)

        assert result["nombre"] == "Pizza Hut"


def test_create_restaurante(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 10

    restaurante = Restaurante(
        id=None,
        nombre="Tacos El Güero",
        direccion="Av. México",
        telefono="555-9999",
        logo="logo3.png",
        canal_youtube="youtube.com/tacos"
    )

    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.create_restaurante(restaurante)

        assert result == 10
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_update_restaurante(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    restaurante = Restaurante(
        id=3,
        nombre="Tacos El Güero Actualizado",
        direccion="Av. México 2",
        telefono="555-8888",
        logo="logo4.png",
        canal_youtube="youtube.com/tacosnuevo"
    )

    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.update_restaurante(restaurante)

        assert result == 1
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_delete_restaurante(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.delete_restaurante(3)

        assert result == 1
        cursor.execute.assert_called_once_with(
            "DELETE FROM restaurante WHERE id = %s",
            (3,)
        )
        connection.commit.assert_called_once()
