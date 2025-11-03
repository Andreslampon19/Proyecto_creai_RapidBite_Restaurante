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

@main.route("/add_preparador", methods = ["POST"])
def add_preparadores():
    try: 
        id = request.json["id"]
        nombre = request.json["nombre"]
        rol = request.json["rol"]
        preparador = Preparador(str(id), nombre, rol)
        
        affected_rows = PreparadorModel.add_preparadores(preparador)

        if affected_rows == 1:
            return jsonify(preparador(id))
        else:
            return jsonify({"message: No esta contrado aún"})
        
        return jsonify({})
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

@main.route("/delete_preparador/<id>", methods = ["DELETE"])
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
    
