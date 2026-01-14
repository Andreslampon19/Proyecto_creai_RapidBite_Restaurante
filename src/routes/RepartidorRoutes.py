from flask import Blueprint, jsonify, request
from src.models.entities.Repartidor import Repartidor
from src.models.RepartidorModel import RepartidorModel

main = Blueprint("repartidor_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_repartidores():
    try:
        repartidores = RepartidorModel.get_repartidores()
        return jsonify(repartidores), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_repartidor(id):
    try:
        repartidor = RepartidorModel.get_repartidor(id)
        if repartidor:
            return jsonify(repartidor), 200
        return jsonify({"message": "Repartidor no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_repartidor():
    try:
        data = request.get_json()

        repartidor = Repartidor(
            id=None,
            nombre=data.get("nombre"),
            telefono=data.get("telefono"),
            vehiculo=data.get("vehiculo")
        )

        new_id = RepartidorModel.create_repartidor(repartidor)
        repartidor.id = new_id

        return jsonify(repartidor.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_repartidor(id):
    try:
        data = request.get_json()

        repartidor = Repartidor(
            id=id,
            nombre=data.get("nombre"),
            telefono=data.get("telefono"),
            vehiculo=data.get("vehiculo")
        )

        affected_rows = RepartidorModel.update_repartidor(repartidor)

        if affected_rows == 1:
            return jsonify(repartidor.to_json()), 200

        return jsonify({"message": "Repartidor no actualizado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_repartidor(id):
    try:
        affected_rows = RepartidorModel.delete_repartidor(id)

        if affected_rows == 1:
            return jsonify({"message": "Repartidor eliminado"}), 200

        return jsonify({"message": "Repartidor no encontrado"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
