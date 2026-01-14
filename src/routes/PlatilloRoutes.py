from flask import Blueprint, jsonify, request
from src.models.entities.Platillo import Platillo
from src.models.PlatilloModel import PlatilloModel

main = Blueprint("platillo_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_platillos():
    try:
        platillos = PlatilloModel.get_platillos()
        return jsonify(platillos), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_platillo(id):
    try:
        platillo = PlatilloModel.get_platillo(id)
        if platillo:
            return jsonify(platillo), 200
        return jsonify({"message": "Platillo no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_platillo():
    try:
        nombre = request.json["nombre"]
        descripcion = request.json["descripcion"]
        precio = request.json["precio"]

        platillo = Platillo(None, nombre, descripcion, precio)
        new_id = PlatilloModel.create_platillo(platillo)

        platillo.id = new_id
        return jsonify(platillo.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_platillo(id):
    try:
        nombre = request.json["nombre"]
        descripcion = request.json["descripcion"]
        precio = request.json["precio"]

        platillo = Platillo(id, nombre, descripcion, precio)
        affected_rows = PlatilloModel.update_platillo(platillo)

        if affected_rows == 1:
            return jsonify(platillo.to_json()), 200
        return jsonify({"message": "Platillo no actualizado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_platillo(id):
    try:
        affected_rows = PlatilloModel.delete_platillo(id)
        if affected_rows == 1:
            return jsonify({"message": "Platillo eliminado"}), 200
        return jsonify({"message": "Platillo no encontrado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
