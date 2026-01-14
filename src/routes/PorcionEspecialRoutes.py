from flask import Blueprint, jsonify, request
from src.models.entities.PorcionEspecial import PorcionEspecial
from src.models.PorcionEspecialModel import PorcionEspecialModel

main = Blueprint("porcion_especial_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_porciones():
    try:
        porciones = PorcionEspecialModel.get_porciones()
        return jsonify(porciones), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_porcion(id):
    try:
        porcion = PorcionEspecialModel.get_porcion(id)
        if porcion:
            return jsonify(porcion), 200
        return jsonify({"message": "Porción especial no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_porcion():
    try:
        data = request.get_json()

        porcion = PorcionEspecial(
            id=None,
            nombre=data.get("nombre"),
            descripcion=data.get("descripcion"),
            platillo_id=data.get("platillo_id")
        )

        new_id = PorcionEspecialModel.create_porcion(porcion)
        porcion.id = new_id

        return jsonify(porcion.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_porcion(id):
    try:
        data = request.get_json()

        porcion = PorcionEspecial(
            id=id,
            nombre=data.get("nombre"),
            descripcion=data.get("descripcion"),
            platillo_id=data.get("platillo_id")
        )

        affected_rows = PorcionEspecialModel.update_porcion(porcion)

        if affected_rows == 1:
            return jsonify(porcion.to_json()), 200

        return jsonify({"message": "Porción especial no actualizada"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_porcion(id):
    try:
        affected_rows = PorcionEspecialModel.delete_porcion(id)
        if affected_rows == 1:
            return jsonify({"message": "Porción especial eliminada"}), 200

        return jsonify({"message": "Porción especial no encontrada"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
