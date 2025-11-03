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


@main.route("/add_vales", methods = ["POST"])
def add_vales():
    try: 
        print("Nuevo Vale de Comida", request.json)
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

@main.route("/delete_vales/<int:id>", methods=["DELETE"])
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