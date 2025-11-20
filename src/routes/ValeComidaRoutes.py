from flask import Blueprint, jsonify, request
from src.models.entities.ValeComida import ValeComida
from src.models.ValeComidaModel import ValeComidaModel

main = Blueprint("vale_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_vales():
    try:
        vales = ValeComidaModel.get_vales()
        return [vales.to_json() for vale in vales]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_vale(id):
    try:
        vale = ValeComidaModel.get_vale(id)
        if vale != None:
            return jsonify(vale.to_json())
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/", methods = ["POST"])
def create_vales():
    try: 
        id = request.json["id"]
        codigo = request.json["codigo"]
        valor = request.json["valor"]
        cliente_id = request.json["cliente_id"]
        fecha_expiracion = request.json["fecha_expiracion"]
        usado = request.json["usado"]
        
        vale = ValeComida(str(id), codigo, valor, cliente_id,fecha_expiracion, usado)

        affect_rows = ValeComidaModel.add_vales(vale)
        if affect_rows == 1:
            return jsonify(vale.id)
        else: 
            return jsonify({"message" : "No se encuentra registrado aun"})

        return jsonify({})
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

@main.route("/<string:id>", methods=["DELETE"])
def delete_vales(id):
    try:
        vales = ValeComida(id, None, None, None)
        affected_rows = ValeComidaModel.delete_vales(vales)

        if affected_rows == 1:
            return jsonify({"message": "Vale Canjeado"})
        else:
            return jsonify({"message": "No se eliminó ningún vale con esa informacion"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500