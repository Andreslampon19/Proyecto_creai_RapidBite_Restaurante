from flask import Blueprint, jsonify, request
from src.models.entities.DetallePedido import DetallePedido
from src.models.DetallePedidoModel import DetallePedidoModel

main = Blueprint("detalle_pedido_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_detalles():
    try:
        detalles = DetallePedidoModel.get_detalles()
        return [detalle.to_json() for detalle in detalles]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
