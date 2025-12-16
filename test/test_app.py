import unittest
from src.app import app

class TestApp(unittest.TestCase):

    def setUp(self):
       
        app.testing = True
        self.client = app.test_client()

   
    def test_404(self):
        response = self.client.get("/ruta-inexistente")
        self.assertEqual(response.status_code, 404)

    
    def test_get_restaurantes(self):
        response = self.client.get("/restaurantes/")
        self.assertEqual(response.status_code, 200)

    
    def test_get_clientes(self):
        response = self.client.get("/clientes/")
        self.assertEqual(response.status_code, 200)

    def test_get_pedidos(self):
        response = self.client.get("/pedido/")
        self.assertEqual(response.status_code, 200)


    def test_get_platillos(self):
        response = self.client.get("/platillos/")
        self.assertEqual(response.status_code, 200)


    def test_get_promociones(self):
        response = self.client.get("/promociones/")
        self.assertEqual(response.status_code, 200)

   
    def test_get_repartidores(self):
        response = self.client.get("/repartidor/")
        self.assertEqual(response.status_code, 200)

   
    def test_get_vales_comida(self):
        response = self.client.get("/vales-comida/")
        self.assertEqual(response.status_code, 200)

   
    def test_get_asignaciones(self):
        response = self.client.get("/asignaciones/")
        self.assertEqual(response.status_code, 200)

  
    def test_get_detalles_pedidos(self):
        response = self.client.get("/detalles-pedidos/")
        self.assertEqual(response.status_code, 200)


    def test_get_porciones_especiales(self):
        response = self.client.get("/porciones-especiales/")
        self.assertEqual(response.status_code, 200)

  
    def test_get_preparadores(self):
        response = self.client.get("/preparador/")
        self.assertEqual(response.status_code, 200)


    def test_get_preparadores_platillo(self):
        response = self.client.get("/preparadores-platillo/")
        self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()
