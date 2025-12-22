from flask import Blueprint, jsonify, request
from src.database.db import get_connection
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo
from src.models.PreparadorPlatilloModel import PreparadorPlatilloModel
from src.utils.serializers import as_json

main = Blueprint("preparadorplatillo_blueprint", __name__)

@classmethod
@main.route("/", methods=["GET"])
def get_asignaciones():
    try:
        asignaciones = PreparadorPlatilloModel.get_preparadores_platillo()
        return jsonify(as_json(asignaciones))
    except Exception as ex:
        raise Exception(ex)


@main.route("/<int:id>", methods=["GET"])
def get_asignacion(id):
    try:
        asignacion = PreparadorPlatilloModel.get_asignacion(id)
        if asignacion:            
            return jsonify(as_json(asignacion)), 200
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
