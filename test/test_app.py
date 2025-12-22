import unittest
from unittest.mock import patch
from src.utils.app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        app.testing = True
        self.client = app.test_client()

    def test_404(self):
        response = self.client.get("/ruta-inexistente")
        self.assertEqual(response.status_code, 404)

    def test_get_restaurantes(self):
        fake_data = [
            {"id": 1, "nombre": "Pizza Hut"},
            {"id": 2, "nombre": "Burger King"},
        ]
        with patch("src.models.RestauranteModel.RestauranteModel.get_restaurantes", return_value=fake_data):
            response = self.client.get("/restaurantes/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Pizza Hut", response.data)

    def test_get_clientes(self):
        fake_data = [
            {"id": 1, "nombre": "Juan"},
            {"id": 2, "nombre": "Maria"},
        ]
        with patch("src.models.ClienteModel.ClienteModel.get_clientes", return_value=fake_data):
            response = self.client.get("/clientes/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Juan", response.data)

    def test_get_platillos(self):
        fake_data = [
            {"id": 1, "nombre": "Tacos"},
            {"id": 2, "nombre": "Pizza"},
        ]
        with patch("src.models.PlatilloModel.PlatilloModel.get_platillos", return_value=fake_data):
            response = self.client.get("/platillos/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Tacos", response.data)

    def test_get_pedidos(self):
        fake_data = [
            {"id": 1, "cliente": "Juan", "platillo": "Tacos"},
        ]
        with patch("src.models.PedidoModel.PedidoModel.get_pedidos", return_value=fake_data):
            response = self.client.get("/pedido/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Tacos", response.data)

    def test_get_promociones(self):
        fake_data = [
            {"id": 1, "descripcion": "2x1 en pizzas"},
        ]
        with patch("src.models.PromocionModel.PromocionModel.get_promociones", return_value=fake_data):
            response = self.client.get("/promociones/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"2x1", response.data)

    def test_get_repartidores(self):
        fake_data = [
            {"id": 1, "nombre": "Carlos"},
        ]
        with patch("src.models.RepartidorModel.RepartidorModel.get_repartidores", return_value=fake_data):
            response = self.client.get("/repartidor/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Carlos", response.data)

    def test_get_vales_comida(self):
        fake_data = [
            {"id": 1, "codigo": "VALE123"},
        ]
        with patch("src.models.ValeComidaModel.ValeComidaModel.get_vales_comida", return_value=fake_data):
            response = self.client.get("/vales-comida/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"VALE123", response.data)

    def test_get_asignaciones(self):
        fake_data = [
            {"id": 1, "pedido": "Tacos", "repartidor": "Carlos"},
        ]
        with patch("src.models.AsignacionModel.AsignacionModel.get_asignaciones", return_value=fake_data):
            response = self.client.get("/asignaciones/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Carlos", response.data)

    def test_get_detalles_pedidos(self):
        fake_data = [
            {"id": 1, "pedido": "Tacos", "cantidad": 2},
        ]
        with patch("src.models.DetallePedidoModel.DetallePedidoModel.get_detalles_pedidos", return_value=fake_data):
            response = self.client.get("/detalles-pedidos/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Tacos", response.data)

    def test_get_porciones_especiales(self):
        fake_data = [
            {"id": 1, "descripcion": "Extra queso"},
        ]
        with patch("src.models.PorcionEspecialModel.PorcionEspecialModel.get_porciones_especiales", return_value=fake_data):
            response = self.client.get("/porciones-especiales/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"queso", response.data)

    def test_get_preparadores(self):
        fake_data = [
            {"id": 1, "nombre": "Luis"},
        ]
        with patch("src.models.PreparadorModel.PreparadorModel.get_preparadores", return_value=fake_data):
            response = self.client.get("/preparador/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Luis", response.data)

    def test_get_preparadores_platillo(self):
        fake_data = [
            {"id": 1, "platillo": "Tacos", "preparador": "Luis"},
        ]
        with patch("src.models.PreparadorPlatilloModel.PreparadorPlatilloModel.get_preparadores_platillo", return_value=fake_data):
            response = self.client.get("/preparadores-platillo/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Tacos", response.data)

if __name__ == "__main__":
    unittest.main()
