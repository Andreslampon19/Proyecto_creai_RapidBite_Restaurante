from flask import Blueprint, jsonify, request
from src.models.entities.Preparador import Preparador
from src.models.PreparadorModel import PreparadorModel

main = Blueprint("preparador_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_preparadores():
    try:
        preparadores = PreparadorModel.get_preparadores()
        return jsonify(preparadores), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_preparador(id):
    try:
        preparador = PreparadorModel.get_preparador(id)
        if preparador:
            return jsonify(preparador), 200
        return jsonify({"message": "Preparador no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_preparador():
    try:
        data = request.get_json()

        preparador = Preparador(
            id=None,
            nombre=data.get("nombre"),
            rol=data.get("rol")
        )

        new_id = PreparadorModel.create_preparador(preparador)
        preparador.id = new_id

        return jsonify(preparador.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_preparador(id):
    try:
        data = request.get_json()

        preparador = Preparador(
            id=id,
            nombre=data.get("nombre"),
            rol=data.get("rol")
        )

        affected_rows = PreparadorModel.update_preparador(preparador)

        if affected_rows == 1:
            return jsonify(preparador.to_json()), 200

        return jsonify({"message": "Preparador no actualizado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_preparador(id):
    try:
        affected_rows = PreparadorModel.delete_preparador(id)

        if affected_rows == 1:
            return jsonify({"message": "Preparador eliminado"}), 200

        return jsonify({"message": "Preparador no encontrado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
