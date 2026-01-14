import pytest
from unittest.mock import patch, MagicMock
from src.models.ClientePromocionModel import ClientePromocionModel
from src.models.entities.ClientePromocion import ClientePromocion


@pytest.fixture
def mock_connection():
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    return connection, cursor


def test_get_cliente_promociones(mock_connection):
    connection, cursor = mock_connection

    cursor.fetchall.return_value = [
        (1, 101, 201, False),
        (2, 101, 202, True)
    ]

    with patch('src.models.ClientePromocionModel.get_connection', return_value=connection):
        result = ClientePromocionModel.get_cliente_promociones(101)

        assert len(result) == 2
        assert result[0]["promocion_id"] == 201
        assert result[1]["usada"] is True



def test_get_cliente_promocion(mock_connection):
    connection, cursor = mock_connection

    cursor.fetchone.return_value = (1, 101, 5, False)

    with patch('src.models.ClientePromocionModel.get_connection', return_value=connection):
        result = ClientePromocionModel.get_cliente_promocion(1)
        assert result['promocion_id'] == 5
        assert result['usada'] is False


def test_create_cliente_promocion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1  
    promocion = ClientePromocion(
        id=None,
        cliente_id=101,
        promocion_id=5,
        usado=False
    )
    with patch('src.models.ClientePromocionModel.get_connection', return_value=connection):
        result = ClientePromocionModel.create_cliente_promocion(promocion)
        assert result == 1
        cursor.execute.assert_called_once()



def test_marcar_usado(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.ClientePromocionModel.get_connection', return_value=connection):
        result = ClientePromocionModel.marcar_usado(1)
        assert result == 1
        cursor.execute.assert_called_once()


def test_delete_cliente_promocion(mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    with patch('src.models.ClientePromocionModel.get_connection', return_value=connection):
        result = ClientePromocionModel.delete_cliente_promocion(1)
        assert result == 1
        cursor.execute.assert_called_once()
