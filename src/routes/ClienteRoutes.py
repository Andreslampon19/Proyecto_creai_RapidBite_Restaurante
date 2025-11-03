from flask import Blueprint, jsonify, request

# Entities
from src.models.entities.Clientes import Cliente

# Models
from src.models.ClienteModel import ClienteModel

main = Blueprint("cliente_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_clientes():
    try:
        clientes = ClienteModel.get_clientes()
        return [cliente.to_json() for cliente in clientes]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<nombre>", methods=["GET"])
def get_cliente(nombre):
    try:
        cliente = ClienteModel.get_cliente(nombre)
        if cliente is not None:
            return jsonify(cliente)
        else:
            return jsonify({}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/add_cliente", methods=["POST"])
def add_cliente():
    try:
        nombre = request.json["nombre"]
        email = request.json["email"]
        direccion = request.json["direccion"]
        telefono = request.json["telefono"]

        cliente = Cliente(None, nombre, email, direccion, telefono)
        affected_rows = ClienteModel.add_cliente(cliente)

        if affected_rows == 1:
            return jsonify(cliente.to_json())
        else:
            return jsonify({"message": "Error on insert"}), 500
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/update_cliente/<nombre>", methods=["PUT"])
def update_cliente(nombre):
    try:
        id = request.json["id"]
        email = request.json["email"]
        direccion = request.json["direccion"]
        telefono = request.json["telefono"]

        cliente = Cliente(id, nombre, email, direccion, telefono)
        affected_rows = ClienteModel.update_cliente(cliente)

        if affected_rows == 1:
            return jsonify(cliente.to_json())
        else:
            return jsonify({"message": "No cliente updated"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/delete_cliente/<nombre>", methods=["DELETE"])
def delete_cliente(nombre):
    try:
        cliente = Cliente(None, nombre)
        affected_rows = ClienteModel.delete_cliente(cliente)

        if affected_rows == 1:
            return jsonify({"message": "Cliente eliminado"})
        else:
            return jsonify({"message": "No cliente deleted"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
