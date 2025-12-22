import pytest
from unittest.mock import MagicMock, patch
from src.models.entities.Restaurante import Restaurante
from src.models.RestauranteModel import RestauranteModel

@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor

  

def test_get_restaurantes(mock_connection):
    connection, cursor = mock_connection
    cursor.__enter__().fetchall.return_value = [
        (1, "Pizza Hut", "Calle 123", "555-1234", "logo.png", "youtube.com/pizzahut"),
        (2, "Burger King", "Av. 456", "555-5678", "logo2.png", "youtube.com/burgerking"),
    ]
    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.get_restaurantes()
        assert len(result) == 2
        assert result[0]["nombre"] == "Pizza Hut"

def test_get_restaurante(mock_connection):
    connection, cursor = mock_connection
    cursor.__enter__().fetchone.return_value = (
        1, "Pizza Hut", "Calle 123", "555-1234", "logo.png", "youtube.com/pizzahut"
    )
    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.get_restaurante(1)
        assert result["nombre"] == "Pizza Hut"

def test_add_restaurante(mock_connection):
    connection, cursor = mock_connection
    cursor.__enter__().rowcount = 1
    restaurante = Restaurante(3, "Tacos El Güero", "Av. México", "555-9999", "logo3.png", "youtube.com/tacos")
    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.add_restaurante(restaurante)
        assert result == 1
        cursor.__enter__().execute.assert_called_once()

def test_delete_restaurante(mock_connection):
    connection, cursor = mock_connection
    cursor.__enter__().rowcount = 1
    restaurante = Restaurante(3, "Tacos El Güero", "Av. México", "555-9999", "logo3.png", "youtube.com/tacos")
    with patch("src.models.RestauranteModel.get_connection", return_value=connection):
        result = RestauranteModel.delete_restaurante(restaurante)
        assert result == 1
