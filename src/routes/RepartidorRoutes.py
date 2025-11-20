from flask import Blueprint, jsonify, request
from src.models.entities.Repartidor import Repartidor
from src.models.RepartidorModel import RepartidorModel

main = Blueprint("repartidor_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_repartidores():
    try:
        repartidores = RepartidorModel.get_repartidores()
        return [repartidor.to_json() for repartidor in repartidores]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_repartidor(id):
    try:
        repartidor = RepartidorModel.get_repartidor(id)
        if repartidor != None:
            return jsonify(repartidor.to_json())
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/", methods=["POST"])
def create_repartidor():
    try:
        nombre = request.json["nombre"]
        telefono = request.json["telefono"]
        vehiculo = request.json["vehiculo"]

        repartidor = Repartidor(None, nombre, telefono, vehiculo)
        affected_rows = RepartidorModel.add_repartidor(repartidor)

        if affected_rows == 1:
            return jsonify(repartidor.to_json())
        else:
            return jsonify({"message": "Error al insertar"}), 500
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods=["DELETE"])
def delete_repartidor(id):
    try:
        repartidor = Repartidor(id, None, None, None)
        affected_rows = RepartidorModel.delete_repartidor(repartidor)

        if affected_rows == 1:
            return jsonify({"message": "Repartidor eliminado"})
        else:
            return jsonify({"message": "No se eliminó ningún repartidor"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
