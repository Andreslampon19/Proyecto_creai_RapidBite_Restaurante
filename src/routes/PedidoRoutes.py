from flask import Blueprint, jsonify, request
import uuid

# Entities
from src.models.entities.Pedido import Pedido

# Models
from src.models.PedidoModel import PedidoModel

main = Blueprint("pedido_blueprint", __name__)

@main.route("/", methods = ["GET"])
def get_pedidos():
    try:
        pedidos = PedidoModel.get_pedidos()
        return [pedido.to_json() for pedido in pedidos]
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

@main.route("/<string:id>/detalles", methods = ["GET"])
def get_pedido(id):
    try:
        pedido = PedidoModel.get_pedido(id)
        if pedido != None:
            return jsonify(pedido.to_json())
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/" , methods = ["POST"])
def create_pedidos():
    try:
        cliente_id = request.json["cliente_id"]
        fecha_pedido = request.json["fecha_pedido"]
        fecha_entrega = request.json["fecha_entrega"]
        estado = request.json["estado"]
        tipo_pago = request.json["tipo_pago"]
        id = uuid.uuid4()
        pedido = Pedido(str(id), cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago)
        affected_rows = PedidoModel.add_pedido(pedido)

        if affected_rows == 1:
            return jsonify(pedido.to_json()), 201
        return jsonify({"message" : "Error on insert"}), 500

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500
    

@main.route("/<string:id>", methods = ["PUT"])
def update_pedidos(nombre):
    try:
        cliente_id = request.json["cliente_id"]
        fecha_pedido = request.json["fecha_pedido"]
        fecha_entrega = request.json["fecha_entrega"]
        estado = request.json["estado"]
        tipo_pago = request.json["tipo_pago"]
        id =  request.json["id"]
       
        pedido = Pedido(cliente_id, fecha_pedido, fecha_entrega, estado, tipo_pago)

        affected_rows = PedidoModel.update_platillos(pedido)    

        if affected_rows == 1:
            return jsonify(pedido.to_json())
        return jsonify({"message" : "No platillo updated"}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500 


@main.route("/<string:id>", methods = ["DELETE"])
def delete_pedidos(id):
    try: 
        pedido = Pedido(id)
        affected_rows = PedidoModel.delete_pedidos(pedido)
        if affected_rows == 1:
            return jsonify(pedido.id), 200
        return jsonify({"message" : "Error on insert"}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500