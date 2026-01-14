from flask import Blueprint, jsonify, request
from src.models.entities.ClientePromocion import ClientePromocion
from src.models.ClientePromocionModel import ClientePromocionModel

main = Blueprint("cliente_promocion_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_cliente_promociones():
    cliente_id = request.args.get("cliente_id")
    promociones = ClientePromocionModel.get_cliente_promociones(cliente_id)
    return jsonify(promociones), 200



@main.route("/<int:id>", methods=["GET"])
def get_cliente_promocion(id):
    promocion = ClientePromocionModel.get_cliente_promocion(id)
    if promocion:
        return jsonify(promocion), 200
    return jsonify({}), 404



@main.route("/", methods=["POST"])
def create_cliente_promocion():
    data = request.get_json()

    promocion = ClientePromocion(
        id=None,
        cliente_id=data.get("cliente_id"),
        promocion_id=data.get("promocion_id"),
        usado=data.get("usado", False)
    )

    new_id = ClientePromocionModel.create_cliente_promocion(promocion)

    if new_id:
        promocion.id = new_id
        return jsonify(promocion.to_json()), 201

    return jsonify({"message": "Error al crear"}), 400


@main.route("/<int:id>", methods=["PUT"])
def marcar_promocion_usada(id):
    affected = ClientePromocionModel.marcar_usado(id)

    if affected == 1:
        return jsonify({"message": "Promoción actualizada"}), 200

    return jsonify({"message": "No encontrado"}), 404



@main.route("/<int:id>", methods=["DELETE"])
def delete_cliente_promocion(id):
    affected = ClientePromocionModel.delete_cliente_promocion(id)

    if affected == 1:
        return jsonify({"message": "Promoción eliminada"}), 200

    return jsonify({"message": "No encontrado"}), 404
