from flask import Blueprint, jsonify, request
from src.models.entities.ClientePromocion import ClientePromocion
from src.models.ClientePromocionModel import ClientePromocionModel

main = Blueprint("cliente_promocion_blueprint", __name__)



@main.route("/", methods=["GET"])
def get_promociones_cliente():
    try:
        cliente_id = request.args.get("cliente_id", type=int)
        promociones = ClientePromocionModel.get_cliente_promociones(cliente_id)
        return jsonify([promocion.to_json() for promocion in promociones])
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_promocion_cliente(cliente_id):
    try:
        promocion = ClientePromocionModel.get_cliente_promociones(cliente_id)
        if promocion:
            return jsonify(promocion), 200
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

@main.route("/", methods=["POST"])
def crear_promocion_cliente():
    try:
        id = request.json["id"]
        cliente_id = request.json["cliente_id"]
        promocion_id = request.json["promocion_id"]
        usado = request.json.get("usado", False)
        nueva_promocion = ClientePromocion(id, cliente_id, promocion_id, usado)
        affected_rows = ClientePromocionModel.add_cliente_promocion(nueva_promocion)
        if affected_rows == 1:
            return jsonify(nueva_promocion.to_json()), 201
        return jsonify({"message": "Error al crear la promoción para el cliente"}), 500
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["PATCH"])
def usar_promocion(cliente_id):
    try:
        ClientePromocionModel.marcar_usado(cliente_id)
        return jsonify({"message": "Promoción marcada como usada"}), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods=["DELETE"])
def eliminar_promocion_cliente(cliente_id):
    try:
        affected_rows = ClientePromocionModel.delete_cliente_promocion(cliente_id)
        if affected_rows == 1:
            return jsonify({"message": "Promoción del cliente eliminada"}), 200
        return jsonify({"message": "Promoción del cliente no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500