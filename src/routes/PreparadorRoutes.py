from flask import Blueprint, jsonify, request
from src.models.entities.Preparador import Preparador
from src.models.PreparadorModel import PreparadorModel

main = Blueprint("preparador_blueprint", __name__)
# Chef
@main.route("/", methods=["GET"])
def get_preparadores():
    try:
        preparadores = PreparadorModel.get_preparadores()
        return [preparador.to_json() for preparador in preparadores]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_preparador(id):
    try:
        preparador = PreparadorModel.get_preparador(id)
        if preparador != None:
            return jsonify(preparador.to_json())
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500



@main.route("/", methods = ["POST"])
def create_preparadores():
    try: 
        id = request.json["id"]
        nombre = request.json["nombre"]
        rol = request.json["rol"]
        preparador = Preparador(str(id), nombre, rol)
        
        affected_rows = PreparadorModel.create_preparadores(preparador)

        if affected_rows == 1:
            return jsonify(preparador(id))
        else:
            return jsonify({"message: No esta contrado aún"})
        
        return jsonify({})
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

@main.route("/<string:id>", methods = ["DELETE"])
def delete_preparadores(id):
    try:
        preparador = Preparador(id)

        affected_rows = PreparadorModel.delete_preparadores(preparador)
        if affected_rows == 1:
            return jsonify(preparador.id)
        else:
            return jsonify({"message" : "Error on insert"})
        
        return jsonify({})
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500
    
