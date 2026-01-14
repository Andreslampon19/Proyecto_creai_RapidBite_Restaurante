from flask import Blueprint, jsonify, request
from src.models.entities.PreparadorPlatillo import PreparadorPlatillo
from src.models.PreparadorPlatilloModel import PreparadorPlatilloModel

main = Blueprint("preparadorplatillo_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_asignaciones():
    try:
        asignaciones = PreparadorPlatilloModel.get_asignaciones()
        return jsonify(asignaciones), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_asignacion(id):
    try:
        asignacion = PreparadorPlatilloModel.get_asignacion(id)
        if asignacion:
            return jsonify(asignacion), 200
        return jsonify({"message": "Asignación no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_asignacion():
    try:
        data = request.get_json()

        asignacion = PreparadorPlatillo(
            id=None,
            preparador_id=data.get("preparador_id"),
            platillo_id=data.get("platillo_id")
        )

        new_id = PreparadorPlatilloModel.create_asignacion(asignacion)
        asignacion.id = new_id

        return jsonify(asignacion.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_asignacion(id):
    try:
        data = request.get_json()

        asignacion = PreparadorPlatillo(
            id=id,
            preparador_id=data.get("preparador_id"),
            platillo_id=data.get("platillo_id")
        )

        affected_rows = PreparadorPlatilloModel.update_asignacion(asignacion)

        if affected_rows == 1:
            return jsonify(asignacion.to_json()), 200

        return jsonify({"message": "Asignación no actualizada"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_asignacion(id):
    try:
        affected_rows = PreparadorPlatilloModel.delete_asignacion(id)

        if affected_rows == 1:
            return jsonify({"message": "Asignación eliminada"}), 200

        return jsonify({"message": "Asignación no encontrada"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
