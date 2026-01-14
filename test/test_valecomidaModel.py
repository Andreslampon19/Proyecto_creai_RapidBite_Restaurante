import pytest
from unittest.mock import MagicMock, patch
from src.models.entities.ValeComida import ValeComida
from src.models.ValeComidaModel import ValeComidaModel


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    connection.commit = MagicMock()
    return connection, cursor


def test_get_vales(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "ABC123", 100, 10, "2026-01-31", False),
        (2, "XYZ789", 200, 20, "2026-02-15", True),
    ]

    with patch("src.models.ValeComidaModel.get_connection", return_value=connection):
        result = ValeComidaModel.get_vales()

        assert len(result) == 2
        assert result[0]["codigo"] == "ABC123"


def test_get_vale(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (
        1, "ABC123", 100, 10, "2026-01-31", False
    )

    with patch("src.models.ValeComidaModel.get_connection", return_value=connection):
        result = ValeComidaModel.get_vale(1)

        assert result["codigo"] == "ABC123"


def test_create_vale(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 10

    vale = ValeComida(
        id=None,
        codigo="ABC123",
        valor=100,
        cliente_id=10,
        fecha_expiracion="2026-01-31",
        usado=False
    )

    with patch("src.models.ValeComidaModel.get_connection", return_value=connection):
        result = ValeComidaModel.create_vale(vale)

        assert result == 10
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_update_vale(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    vale = ValeComida(
        id=1,
        codigo="ABC123",
        valor=150,
        cliente_id=10,
        fecha_expiracion="2026-02-01",
        usado=True
    )

    with patch("src.models.ValeComidaModel.get_connection", return_value=connection):
        result = ValeComidaModel.update_vale(vale)

        assert result == 1
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_delete_vale(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch("src.models.ValeComidaModel.get_connection", return_value=connection):
        result = ValeComidaModel.delete_vale(1)

        assert result == 1
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()
