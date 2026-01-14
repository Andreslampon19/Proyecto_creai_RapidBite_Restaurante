import pytest
from unittest.mock import patch, MagicMock
from src.models.PreparadorModel import PreparadorModel
from src.models.entities.Preparador import Preparador


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    connection.commit = MagicMock()
    return connection, cursor


def test_get_preparadores(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "Carlos", "Chef"),
        (2, "Ana", "Ayudante")
    ]

    with patch('src.models.PreparadorModel.get_connection', return_value=connection):
        result = PreparadorModel.get_preparadores()

        assert len(result) == 2
        assert result[0]["nombre"] == "Carlos"
        assert result[1]["rol"] == "Ayudante"


def test_get_preparador(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (1, "Carlos", "Chef")

    with patch('src.models.PreparadorModel.get_connection', return_value=connection):
        result = PreparadorModel.get_preparador(1)

        assert result["id"] == 1
        assert result["rol"] == "Chef"


def test_get_preparador_not_found(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = None

    with patch('src.models.PreparadorModel.get_connection', return_value=connection):
        result = PreparadorModel.get_preparador(999)

        assert result is None


def test_create_preparador(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 1

    preparador = Preparador(
        id=None,
        nombre="Carlos",
        rol="Chef"
    )

    with patch('src.models.PreparadorModel.get_connection', return_value=connection):
        result = PreparadorModel.create_preparador(preparador)

        assert result == 1
        cursor.execute.assert_called_once_with(
            "INSERT INTO preparador (nombre, rol) VALUES (%s, %s)",
            ("Carlos", "Chef")
        )
        connection.commit.assert_called_once()


def test_update_preparador(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    preparador = Preparador(
        id=1,
        nombre="Carlos Actualizado",
        rol="Chef Senior"
    )

    with patch('src.models.PreparadorModel.get_connection', return_value=connection):
        result = PreparadorModel.update_preparador(preparador)

        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_preparador(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.PreparadorModel.get_connection', return_value=connection):
        result = PreparadorModel.delete_preparador(1)

        assert result == 1
        cursor.execute.assert_called_once_with(
            "DELETE FROM preparador WHERE id = %s",
            (1,)
        )
        connection.commit.assert_called_once()
