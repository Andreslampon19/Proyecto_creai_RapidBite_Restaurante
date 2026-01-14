from flask import Blueprint, jsonify, request
from src.models.entities.ValeComida import ValeComida
from src.models.ValeComidaModel import ValeComidaModel

main = Blueprint("vale_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_vales():
    vales = ValeComidaModel.get_vales()
    return jsonify(vales), 200


@main.route("/<int:id>", methods=["GET"])
def get_vale(id):
    vale = ValeComidaModel.get_vale(id)
    if vale:
        return jsonify(vale), 200
    return jsonify({}), 404


@main.route("/", methods=["POST"])
def create_vale():
    data = request.get_json()

    vale = ValeComida(
        id=None,
        codigo=data.get("codigo"),
        valor=data.get("valor"),
        cliente_id=data.get("cliente_id"),
        fecha_expiracion=data.get("fecha_expiracion"),
        usado=data.get("usado", False)
    )

    new_id = ValeComidaModel.create_vale(vale)

    if new_id:
        vale.id = new_id
        return jsonify(vale.to_json()), 201

    return jsonify({}), 400


@main.route("/<int:id>", methods=["PUT"])
def update_vale(id):
    data = request.get_json()

    vale = ValeComida(
        id=id,
        codigo=data.get("codigo"),
        valor=data.get("valor"),
        cliente_id=data.get("cliente_id"),
        fecha_expiracion=data.get("fecha_expiracion"),
        usado=data.get("usado", False)
    )

    affected = ValeComidaModel.update_vale(vale)

    if affected == 1:
        return jsonify(vale.to_json()), 200

    return jsonify({}), 404


@main.route("/<int:id>", methods=["DELETE"])
def delete_vale(id):
    affected = ValeComidaModel.delete_vale(id)

    if affected == 1:
        return jsonify({}), 200

    return jsonify({}), 404
