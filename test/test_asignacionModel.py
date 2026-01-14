import pytest
from unittest.mock import patch, MagicMock
from src.models.AsignacionModel import AsignacionModel
from src.models.entities.Asignacion import Asignacion


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor


def test_get_asignaciones(mock_connection):
    connection, cursor = mock_connection

    # CORRECTO: fetchall se llama directamente sobre cursor, no sobre __enter__()
    cursor.fetchall.return_value = [
        (1, 10, 20, 30),
        (2, 11, 21, 31)
    ]

    with patch('src.models.AsignacionModel.get_connection', return_value=connection):
        result = AsignacionModel.get_asignaciones()

        assert len(result) == 2
        assert isinstance(result[0], Asignacion)
        assert result[0].pedido_id == 10
        assert result[1].repartidor_id == 31


def test_get_asignacion(mock_connection):
    connection, cursor = mock_connection

    # CORRECTO: get_asignacion usa fetchone(), no fetchall()
    cursor.fetchone.return_value = (1, 10, 20, 30)

    with patch('src.models.AsignacionModel.get_connection', return_value=connection):
        result = AsignacionModel.get_asignacion(1)

        assert result["pedido_id"] == 10
        assert result["repartidor_id"] == 30


def test_create_asignacion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    asignacion = Asignacion(
        id=None,
        pedido_id=10,
        preparador_id=20,
        repartidor_id=30
    )

    with patch('src.models.AsignacionModel.get_connection', return_value=connection):
        result = AsignacionModel.create_asignacion(asignacion)

        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_asignacion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.AsignacionModel.get_connection', return_value=connection):
        result = AsignacionModel.delete_asignacion(1)

        assert result == 1
        cursor.execute.assert_called_once()
