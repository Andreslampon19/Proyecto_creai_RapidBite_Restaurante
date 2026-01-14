import pytest
from unittest.mock import patch, MagicMock
from src.models.PreparadorPlatilloModel import PreparadorPlatilloModel
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    connection.commit = MagicMock()
    return connection, cursor


def test_get_asignaciones(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, 101, 201),
        (2, 102, 202)
    ]

    with patch('src.models.PreparadorPlatilloModel.get_connection', return_value=connection):
        result = PreparadorPlatilloModel.get_asignaciones()

        assert len(result) == 2
        assert result[0]["preparador_id"] == 101
        assert result[1]["platillo_id"] == 202


def test_get_asignacion(mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (1, 101, 201)

    with patch('src.models.PreparadorPlatilloModel.get_connection', return_value=connection):
        result = PreparadorPlatilloModel.get_asignacion(1)

        assert result["id"] == 1
        assert result["platillo_id"] == 201


def test_create_asignacion(mock_connection):
    connection, cursor = mock_connection
    cursor.lastrowid = 5

    asignacion = PreparadorPlatillo(
        id=None,
        preparador_id=101,
        platillo_id=201
    )

    with patch('src.models.PreparadorPlatilloModel.get_connection', return_value=connection):
        result = PreparadorPlatilloModel.create_asignacion(asignacion)

        assert result == 5
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_update_asignacion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    asignacion = PreparadorPlatillo(
        id=1,
        preparador_id=150,
        platillo_id=250
    )

    with patch('src.models.PreparadorPlatilloModel.get_connection', return_value=connection):
        result = PreparadorPlatilloModel.update_asignacion(asignacion)

        assert result == 1
        cursor.execute.assert_called_once()
        connection.commit.assert_called_once()


def test_delete_asignacion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.PreparadorPlatilloModel.get_connection', return_value=connection):
        result = PreparadorPlatilloModel.delete_asignacion(1)

        assert result == 1
        cursor.execute.assert_called_once_with(
            "DELETE FROM preparadorplatillo WHERE id = %s",
            (1,)
        )
        connection.commit.assert_called_once()
