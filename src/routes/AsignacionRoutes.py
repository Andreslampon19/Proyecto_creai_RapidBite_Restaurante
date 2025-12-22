from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
from src.models.entities.Asignacion import Asignacion
from src.models.AsignacionModel import AsignacionModel

main = Blueprint("asignacion_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_asignaciones():
    try:
        asignaciones = AsignacionModel.get_asignaciones()
        return jsonify(as_json(asignaciones))
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    

@main.route("/<int:id>", methods=["GET"])
def get_asignacion(id):
    try:
        asignacion = AsignacionModel.get_asignacion(id)
        if asignacion:
            return jsonify(as_json(asignacion)), 201
        return jsonify({"message": "Asignacion no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    
@main.route("/", methods=["POST"])
def create_asignacion():
    try:
        id = request.json["id"]
        pedido_id = request.json["pedido_id"]
        preparador_id = request.json["preparador_id"]
        repartidor_id = request.json["repartidor_id"]
        asignacion = Asignacion(id, pedido_id, preparador_id, repartidor_id)
        affected_rows = AsignacionModel.add_asignacion(asignacion)
        if affected_rows == 1:
            return jsonify(as_json(asignacion)), 201
        return jsonify({"message": "Error al crear la asignacion"}), 500
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    
@main.route("/<int:id>", methods=["DELETE"])
def delete_asignacion(id):
    try:
        asignacion = Asignacion(id)
        affected_rows = AsignacionModel.delete_asignacion(asignacion)
        if affected_rows == 1:
            return jsonify({"message": "Asignacion eliminada"}), 200
        return jsonify({"message": "Asignacion no eliminada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
