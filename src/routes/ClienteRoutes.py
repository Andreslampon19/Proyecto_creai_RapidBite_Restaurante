from flask import Blueprint, jsonify, request
from src.models.entities.Cliente import Cliente
from src.models.ClienteModel import ClienteModel

main = Blueprint("cliente_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_clientes():
    try:
        clientes = ClienteModel.get_clientes()
        return jsonify(clientes), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_cliente(id):
    try:
        cliente = ClienteModel.get_cliente(id)
        if cliente:
            return jsonify(cliente), 200
        return jsonify({"message": "Cliente no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_cliente():
    try:
        data = request.get_json()

        cliente = Cliente(
            id=None,
            nombre=data.get("nombre"),
            email=data.get("email"),
            direccion=data.get("direccion"),
            telefono=data.get("telefono")
        )

        ClienteModel.create_cliente(cliente)

        return jsonify(cliente.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_cliente(id):
    try:
        data = request.get_json()

        cliente = Cliente(
            id=id,
            nombre=data.get("nombre"),
            email=data.get("email"),
            direccion=data.get("direccion"),
            telefono=data.get("telefono")
        )

        ClienteModel.update_cliente(cliente)

        return jsonify(cliente.to_json()), 200

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_cliente(id):
    try:
        ClienteModel.delete_cliente(id)
        return jsonify({"message": "Cliente eliminado"}), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
