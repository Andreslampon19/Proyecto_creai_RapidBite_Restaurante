from flask import Blueprint, jsonify, request
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo
from src.models.PreparadorPlatilloModel import PreparadorPlatilloModel

main = Blueprint("preparadorplatillo_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_asignaciones():
    try:
        asignaciones = PreparadorPlatilloModel.get_all()
        return [a.to_json() for a in asignaciones]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods=["GET"])
def get_asignacion(id):
    try:
        aginacion = PreparadorPlatilloModel.get_asingacion(id)
        if aginacion != None:
            return jsonify(aginacion.to_json())
        return jsonify({}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    

@main.route("/", methods=["POST"])
def create_asignacion():
    try:
        data = request.json
        preparador_id = data["preparador_id"]
        platillo_id = data["platillo_id"]
        asignacion = PreparadorPlatillo(None, preparador_id, platillo_id)
        PreparadorPlatilloModel.add(asignacion)
        return jsonify({"message": "Asignación creada"}), 201
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods=["DELETE"])
def delete_asignaciones(id):
    try:
        affected_rows = PreparadorPlatilloModel.delete(id)
        if affected_rows == 1:
            return jsonify({"message": "Asignación eliminada"})
        else:
            return jsonify({"message": "No se encontró la asignación"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500