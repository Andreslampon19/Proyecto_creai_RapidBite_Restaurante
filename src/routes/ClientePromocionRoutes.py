from flask import Blueprint, jsonify, request
from src.models.entities.ClientePromocion import ClientePromocion
from src.models.ClientePromocionModel import ClientePromocionModel

main = Blueprint("cliente_promocion_blueprint", __name__)

@main.route("/cliente/<cliente_id>/promociones", methods=["GET"])
def get_promociones_cliente(cliente_id):
    try:
        promociones = ClientePromocionModel.get_cliente_promociones(cliente_id)
        return [promocion.to_json() for promocion in promociones]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/cliente/promocion/usar/<int:id>", methods=["PATCH"])
def usar_promocion(id):
    try:
        ClientePromocionModel.marcar_usado(id)
        return jsonify({"message": "Promoción marcada como usada"})
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
