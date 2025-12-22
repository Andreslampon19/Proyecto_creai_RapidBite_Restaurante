from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
from src.models.entities.Restaurante import Restaurante
from src.models.RestauranteModel import RestauranteModel

main = Blueprint("restaurante_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_restaurantes():
    try:
        restaurantes = RestauranteModel.get_restaurantes()
        return jsonify(as_json(restaurantes))
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods = ["GET"])
def get_restaurante(id):
    try:
        restaurante = RestauranteModel.get_restaurante(id)
        if restaurante != None:
            return jsonify(as_json(restaurante))
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500



@main.route("/", methods=["POST"])
def create_restaurante():
    try:
        id = request.json["id"]
        nombre = request.json["nombre"]
        direccion = request.json["direccion"]
        telefono = request.json["telefono"]
        logo = request.json["logo"]
        canal_youtube = request.json["canal_youtube"]
        restaurante = Restaurante(str(id), nombre,direccion, telefono, logo, canal_youtube)
        affected = RestauranteModel.add_restaurante(restaurante)
        if affected == 1:
            return jsonify(as_json(restaurante)), 201
        return jsonify({"message": "No se pudo crear el restaurante"}), 400
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["DELETE"])
def delete_restaurante(id):
    try:
        restaurante = Restaurante(id, None, None, None)
        affected_rows = RestauranteModel.delete_restaurante(restaurante)

        if affected_rows == 1:
            return jsonify({"message": "Restaurante eliminado"})
        else:
            return jsonify({"message": "No se eliminó ningún restaurante"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500