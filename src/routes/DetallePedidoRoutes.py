from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
from src.models.entities.DetallePedido import DetallePedido
from src.models.DetallePedidoModel import DetallePedidoModel

main = Blueprint("detalle_pedido_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_detalles():
    try:
        detalles = DetallePedidoModel.get_detalles_pedidos()
        return jsonify(as_json(detalles))
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods=["GET"])
def get_detalle(id):
    try:
        detalle = DetallePedidoModel.get_detalle(id)
        if detalle != None:
            return jsonify(as_json(detalle))
        return jsonify({}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    
@main.route("/", methods=["POST"])
def crear_detalle():
    try:
        id = request.json["id"]
        pedido_id = request.json["pedido_id"]
        platillo_id = request.json["platillo_id"]
        cantidad = request.json["cantidad"]
        nuevo_detalle = DetallePedido(id, pedido_id, platillo_id, cantidad)
        affected_rows = DetallePedidoModel.add_detalle(nuevo_detalle)
        if affected_rows == 1:
            return jsonify(as_json(nuevo_detalle)), 201
        return jsonify({"message": "Error al crear el detalle del pedido"}), 500
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    

@main.route("/<string:id>", methods=["DELETE"])
def eliminar_detalle(id):
    try:
        affected_rows = DetallePedidoModel.delete_detalle(id)
        if affected_rows == 1:
            return jsonify({"message": "Detalle del pedido eliminado"}), 200
        return jsonify({"message": "Detalle del pedido no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500