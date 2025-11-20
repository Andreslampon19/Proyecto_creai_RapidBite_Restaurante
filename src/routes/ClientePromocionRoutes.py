from flask import Blueprint, jsonify, request
from src.models.entities.ClientePromocion import ClientePromocion
from src.models.ClientePromocionModel import ClientePromocionModel

main = Blueprint("cliente_promocion_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_promociones_cliente(cliente_id):
    try:
        promociones = ClientePromocionModel.get_cliente_promociones(cliente_id)
        return [promocion.to_json() for promocion in promociones]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_promocion_cliente(cliente_id):
    try:
        promocion = ClientePromocionModel.get_cliente_promociones(cliente_id)
        if promocion != None:
            return jsonify(promocion.to_json())
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/<string:id>", methods=["PATCH"])
def usar_promocion(cliente_id):
    try:
        ClientePromocionModel.marcar_usado(cliente_id)
        return jsonify({"message": "Promoción marcada como usada"})
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

#BLueprint Promociones 
#Cliente id