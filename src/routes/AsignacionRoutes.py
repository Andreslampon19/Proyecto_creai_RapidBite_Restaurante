from flask import Blueprint, jsonify, request
from src.models.entities.Asignacion import Asignacion
from src.models.AsignacionModel import AsignacionModel

main = Blueprint("asignacion_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_asignaciones():
    try:
        asignaciones = AsignacionModel.get_asignaciones()
        return [asignacion.to_json() for asignacion in asignaciones]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
