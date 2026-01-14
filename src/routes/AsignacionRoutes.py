from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
from src.models.entities.Asignacion import Asignacion
from src.models.AsignacionModel import AsignacionModel

main = Blueprint("asignacion_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_asignaciones():
    try:
        asignaciones = AsignacionModel.get_asignaciones()
        return jsonify(as_json(asignaciones)), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_asignacion(id):
    try:
        asignacion = AsignacionModel.get_asignacion(id)
        if asignacion:
            return jsonify(asignacion), 200
        return jsonify({"message": "Asignación no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_asignacion():
    try:
        data = request.get_json()

        asignacion = Asignacion(
            None,
            data.get("pedido_id"),
            data.get("preparador_id"),
            data.get("repartidor_id")
        )

        affected_rows = AsignacionModel.create_asignacion(asignacion)

        if affected_rows == 1:
            return jsonify(as_json(asignacion)), 201

        return jsonify({"message": "Error al crear la asignación"}), 500

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_asignacion(id):
    try:
        affected_rows = AsignacionModel.delete_asignacion(id)

        if affected_rows == 1:
            return jsonify({"message": "Asignación eliminada"}), 200

        return jsonify({"message": "Asignación no encontrada"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
