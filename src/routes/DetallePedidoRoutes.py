from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
from src.models.entities.DetallePedido import DetallePedido
from src.models.DetallePedidoModel import DetallePedidoModel

main = Blueprint("detalle_pedido_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_detalles():
    try:
        detalles = DetallePedidoModel.get_detalles()
        return jsonify(as_json(detalles)), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["GET"])
def get_detalle(id):
    try:
        detalle = DetallePedidoModel.get_detalle(id)
        if detalle:
            return jsonify(detalle), 200
        return jsonify({"message": "Detalle no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_detalle():
    try:
        data = request.get_json()

        detalle = DetallePedido(
            id=None,
            pedido_id=data.get("pedido_id"),
            platillo_id=data.get("platillo_id"),
            cantidad=data.get("cantidad"),
            porcion_especial_id=data.get("porcion_especial_id")
        )

        new_id = DetallePedidoModel.create_detalle(detalle)

        detalle.id = new_id

        return jsonify(as_json(detalle)), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["PUT"])
def update_detalle(id):
    try:
        data = request.get_json()

        detalle = DetallePedido(
            id=id,
            pedido_id=data.get("pedido_id"),
            platillo_id=data.get("platillo_id"),
            cantidad=data.get("cantidad"),
            porcion_especial_id=data.get("porcion_especial_id")
        )

        affected_rows = DetallePedidoModel.update_detalle(detalle)

        if affected_rows == 1:
            return jsonify(as_json(detalle)), 200

        return jsonify({"message": "Detalle no actualizado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["DELETE"])
def delete_detalle(id):
    try:
        affected_rows = DetallePedidoModel.delete_detalle(id)

        if affected_rows == 1:
            return jsonify({"message": "Detalle eliminado"}), 200

        return jsonify({"message": "Detalle no encontrado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
