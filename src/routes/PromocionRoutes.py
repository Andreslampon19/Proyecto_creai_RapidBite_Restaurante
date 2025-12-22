from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
from src.models.entities.Promocion import Promocion
from src.models.PromocionModel import PromocionModel

main = Blueprint("promocion_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_promociones():
    try:
        promociones = PromocionModel.get_promociones()
        return jsonify(as_json(promociones))
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_promocion(id):
    try:
        promocion = PromocionModel.get_promocion(id)
        if promocion != None:
            return jsonify(as_json(promocion))
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/", methods=["POST"])
def create_promocion():
    try:
        nombre = request.json["nombre"]
        descripcion = request.json["descripcion"]
        fecha_inicio = request.json["fecha_inicio"]
        fecha_fin = request.json["fecha_fin"]
        tipo_descuento = request.json["tipo_descuento"]
        valor = request.json["valor"]
        promocion = Promocion(None, nombre, descripcion, fecha_inicio, fecha_fin, tipo_descuento, valor)
        PromocionModel.add_promocion(promocion)
        return jsonify(as_json(promocion)), 201
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods=["DELETE"])
def delete_promocion(id):
    try:
        affected_rows = PromocionModel.delete_promocion(id)
        if affected_rows == 1:
            return jsonify({"message" : "Promocion eliminada"}), 200
        return jsonify({"message": "No ha sido eliminado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    