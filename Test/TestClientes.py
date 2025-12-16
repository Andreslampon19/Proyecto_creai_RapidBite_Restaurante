import unittest
from unittest.mock import patch, MagicMock
from src.models.ClienteModel import ClienteModel
from src.models.entities.Clientes import Cliente

class TestClienteModelMock(unittest.TestCase):

    @patch("src.models.ClienteModel.get_connection")
    def test_get_clientes(self, mock_conn):
     
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [
            (1, "Cliente Mock", "mock@test.com", "Calle Falsa", "555-0000")
        ]
        mock_conn.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

        clientes = ClienteModel.get_clientes()
        self.assertEqual(len(clientes), 1)
        self.assertEqual(clientes[0]["nombre"], "Cliente Mock")

    @patch("src.models.ClienteModel.get_connection")
    def test_add_cliente(self, mock_conn):
        mock_cursor = MagicMock()
        mock_cursor.rowcount = 1
        mock_conn.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value = mock_cursor

        cliente = Cliente(None, "Cliente Mock", "mock@test.com", "Calle Falsa", "555-0000")
        rows = ClienteModel.add_cliente(cliente)
        self.assertEqual(rows, 1)

if __name__ == "__main__":
    unittest.main()
