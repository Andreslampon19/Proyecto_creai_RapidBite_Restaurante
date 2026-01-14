from flask import Blueprint, jsonify, request
from src.models.entities.Restaurante import Restaurante
from src.models.RestauranteModel import RestauranteModel

main = Blueprint("restaurante_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_restaurantes():
    try:
        restaurantes = RestauranteModel.get_restaurantes()
        return jsonify(restaurantes), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_restaurante(id):
    try:
        restaurante = RestauranteModel.get_restaurante(id)
        if restaurante:
            return jsonify(restaurante), 200
        return jsonify({"message": "Restaurante no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_restaurante():
    try:
        data = request.get_json()

        restaurante = Restaurante(
            id=None,
            nombre=data.get("nombre"),
            direccion=data.get("direccion"),
            telefono=data.get("telefono"),
            logo=data.get("logo"),
            canal_youtube=data.get("canal_youtube")
        )

        new_id = RestauranteModel.create_restaurante(restaurante)
        restaurante.id = new_id

        return jsonify(restaurante.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_restaurante(id):
    try:
        data = request.get_json()

        restaurante = Restaurante(
            id=id,
            nombre=data.get("nombre"),
            direccion=data.get("direccion"),
            telefono=data.get("telefono"),
            logo=data.get("logo"),
            canal_youtube=data.get("canal_youtube")
        )

        affected_rows = RestauranteModel.update_restaurante(restaurante)

        if affected_rows == 1:
            return jsonify(restaurante.to_json()), 200

        return jsonify({"message": "Restaurante no actualizado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_restaurante(id):
    try:
        affected_rows = RestauranteModel.delete_restaurante(id)

        if affected_rows == 1:
            return jsonify({"message": "Restaurante eliminado"}), 200

        return jsonify({"message": "Restaurante no encontrado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
