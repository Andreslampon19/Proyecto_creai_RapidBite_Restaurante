from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
from src.models.entities.PorcionEspecial import PorcionEspecial
from src.models.PorcionEspecialModel import PorcionEspecialModel

main = Blueprint("porcion_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_porciones():
    try:
        porciones = PorcionEspecialModel.get_porciones_especiales()
        return jsonify(as_json(porciones))
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<int:porcion_id>", methods=["GET"])
def get_porcion(porcion_id):
    try:
        porcion = PorcionEspecialModel.get_porcion(porcion_id)
        if porcion:
            return jsonify(as_json(porcion)), 200
        return jsonify({"message": "Porción especial no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    
@main.route("/", methods=["POST"])
def add_porcion():
    try:
        nombre = request.json.get("nombre")
        descripcion = request.json.get("descripcion")
        platillo_id = request.json.get("platillo_id")
        nueva_porcion = PorcionEspecial(id, nombre=nombre, descripcion=descripcion, platillo_id=platillo_id)
        porcion_id = PorcionEspecialModel.add_porcion(nueva_porcion)
        return jsonify({"message": "Porción especial agregada", "porcion_id": porcion_id}), 201
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:porcion_id>", methods=["DELETE"])
def delete_porcion(porcion_id):
    try:
        affected_rows = PorcionEspecialModel.delete_porcion(porcion_id)
        if affected_rows > 0:
            return jsonify({"message": "Porción especial eliminada"}), 200
        return jsonify({"message": "Porción especial no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500