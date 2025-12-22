
from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
import uuid

# Entities
from src.models.entities.Clientes import Cliente

# Models
from src.models.ClienteModel import ClienteModel

main = Blueprint("cliente_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_clientes():
    try:
        clientes = ClienteModel.get_clientes()
        return jsonify(as_json(clientes))
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["GET"])
def get_cliente(id):
    try:
        cliente = ClienteModel.get_cliente(id)
        if cliente:
            return jsonify(cliente), 200       
        return jsonify({"Error: Cliente no encontrado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_cliente():
    try:

        nombre = request.json["nombre"]
        email = request.json["email"]
        direccion = request.json["direccion"]
        telefono = request.json["telefono"]
        id = uuid.uuid4()
        cliente = Cliente(str(id), nombre, email, direccion, telefono)
        affected_rows = ClienteModel.add_cliente(cliente)
        if affected_rows == 1:
                return jsonify(as_json(cliente)), 201
        return jsonify({"message": "Error on insert"}), 400
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<string:id>", methods=["PUT"])
def update_clientes(id):
    try:
        nombre = request.json["nombre"]
        email = request.json["email"]
        direccion = request.json["direccion"]
        telefono = request.json["telefono"]
        cliente = Cliente(id, nombre, email, direccion, telefono)
        affected_rows = ClienteModel.update_clientes(cliente)
        if affected_rows == 1:
                return jsonify(as_json(cliente))
        return jsonify({"message": "No cliente actualizado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
    

@main.route("/<string:id>", methods=["DELETE"])
def delete_cliente(id):
    try:
        cliente = Cliente(id)
        affected_rows = ClienteModel.delete_cliente(cliente)
        if affected_rows == 1:
            return jsonify({"message": "Cliente eliminado"}), 200
        return jsonify({"message": "No ha sido eliminado"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

