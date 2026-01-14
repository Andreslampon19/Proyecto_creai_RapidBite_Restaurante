from flask import Blueprint, jsonify, request
from src.models.entities.Pedido import Pedido
from src.models.PedidoModel import PedidoModel

main = Blueprint("pedido_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_pedidos():
    try:
        pedidos = PedidoModel.get_pedidos()
        return jsonify(pedidos), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["GET"])
def get_pedido(id):
    try:
        pedido = PedidoModel.get_pedido(id)
        if pedido:
            return jsonify(pedido), 200
        return jsonify({"message": "Pedido no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_pedido():
    try:
        data = request.get_json()

        pedido = Pedido(
            id=None,
            cliente_id=data.get("cliente_id"),
            fecha_pedido=data.get("fecha_pedido"),
            fecha_entrega=data.get("fecha_entrega"),
            estado=data.get("estado"),
            tipo_pago=data.get("tipo_pago")
        )

        new_id = PedidoModel.create_pedido(pedido)
        pedido.id = new_id

        return jsonify(pedido.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["PUT"])
def update_pedido(id):
    try:
        data = request.get_json()

        pedido = Pedido(
            id=id,
            cliente_id=None,  
            fecha_pedido=None,  
            fecha_entrega=data.get("fecha_entrega"),
            estado=data.get("estado"),
            tipo_pago=data.get("tipo_pago")
        )

        affected_rows = PedidoModel.update_pedido(pedido)

        if affected_rows == 1:
            return jsonify(pedido.to_json()), 200

        return jsonify({"message": "Pedido no actualizado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["DELETE"])
def delete_pedido(id):
    try:
        affected_rows = PedidoModel.delete_pedido(id)

        if affected_rows == 1:
            return jsonify({"message": "Pedido eliminado"}), 200

        return jsonify({"message": "Pedido no encontrado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
