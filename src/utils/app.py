from flask import Flask

from flask_cors import CORS
import psycopg2

#Rutas
from src.routes import (
    PedidoRoutes,
    PlatillosRoutes,
    RestauranteRoutes,
    AsignacionRoutes,
    ClientePromocionRoutes,
    ClienteRoutes,
    DetallePedidoRoutes,
    PorcionEspecialRoutes,
    PreparadorPlatilloRoutes,
    PromocionRoutes,
    ValeComidaRoutes,
    PreparadorRoutes, 
    RepartidorRoutes
)

from src.routes.RestauranteRoutes import main as restaurante_blueprint

#Configuracion
from src.utils.config import DevelopmentConfig


app = Flask(__name__)
app.config.from_object(DevelopmentConfig)



CORS(app, resources = {"*" : {"origins" : "http://localhost:5000"}})




# Manejo de errores
@app.errorhandler(404)
def page_not_found(error):
    return "<h1>Not found page</h1>", 404


# Blueprints

# Orden rutas principales app.register_blueprint(PlatillosRoutes.main, url_prefix="/platillos")
app.register_blueprint(RestauranteRoutes.main, url_prefix="/restaurantes")
app.register_blueprint(AsignacionRoutes.main, url_prefix="/asignaciones")
app.register_blueprint(ClientePromocionRoutes.main, url_prefix="/cliente/promociones")
app.register_blueprint(ClienteRoutes.main, url_prefix="/clientes")
app.register_blueprint(DetallePedidoRoutes.main, url_prefix="/detalles-pedidos")
app.register_blueprint(PorcionEspecialRoutes.main, url_prefix="/porciones-especiales")
app.register_blueprint(PreparadorPlatilloRoutes.main, url_prefix="/preparadores-platillo")
app.register_blueprint(PromocionRoutes.main, url_prefix="/promociones")
app.register_blueprint(ValeComidaRoutes.main, url_prefix="/vales-comida")
app.register_blueprint(PedidoRoutes.main, url_prefix="/pedido")
app.register_blueprint(PreparadorRoutes.main, url_prefix="/preparador")
app.register_blueprint(RepartidorRoutes.main, url_prefix="/repartidor")
app.register_blueprint(PlatillosRoutes.main, url_prefix="/platillos")





# Inicio del servidor
if __name__ == "__main__":
    app.run(debug=True)
