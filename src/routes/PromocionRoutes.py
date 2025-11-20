from flask import Blueprint, jsonify, request
from src.models.entities.Promocion import Promocion
from src.models.PromocionModel import PromocionModel

main = Blueprint("promocion_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_promociones():
    try:
        promociones = PromocionModel.get_promociones()
        return [p.to_json() for p in promociones]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_promocion(id):
    try:
        promocion = PromocionModel.get_promocion(id)
        if promocion != None:
            return jsonify(promocion.to_json())
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/", methods=["POST"])
def create_promocion():
    try:
        data = request.json
        nombre = data["nombre"]
        descripcion = data.get("descripcion")
        fecha_inicio = data["fecha_inicio"]
        fecha_fin = data["fecha_fin"]
        tipo_descuento = data["tipo_descuento"]
        valor = data["valor"]

        promocion = Promocion(None, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor)
        PromocionModel.add_promocion(promocion)
        return jsonify(promocion.to_json()), 201
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
