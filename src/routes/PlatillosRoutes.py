from flask import Blueprint, jsonify, request
from src.utils.serializers import as_json
import uuid

# Entities
from src.models.entities.Platillo import Platillos

# Models
from src.models.PlatilloModel import PlatilloModel

main = Blueprint("platillo_blueprint", __name__)

@main.route("/", methods = ["GET"])
def get_platillos():
    try:
        platillos = PlatilloModel.get_platillos()
        return jsonify(as_json(platillos))
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

@main.route("/<string:id>", methods = ["GET"])
def get_platillo(id):
    try:
        platillo = PlatilloModel.get_platillo(id)
        if platillo:
            return jsonify(as_json(platillo)), 200
        return jsonify({}), 404

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/" , methods = ["POST"])
def create_platillos():
    try:
        id = request.json.get("id")
        nombre = request.json["nombre"]
        descripcion = request.json["descripcion"]
        precio = request.json["precio"]
        platillo = Platillos (id, nombre, descripcion, precio)
        affected_rows = PlatilloModel.add_platillos(platillo)

        if affected_rows == 1:
            return jsonify(platillo.to_json()), 201
        return jsonify({"message" : "Error on insert"}), 500

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500
    

@main.route("/<string:id>", methods = ["PUT"])
def update_platillos(id):
    try:
        nombre = request.json["nombre"]
        descripcion = request.json["descripcion"]
        precio = request.json["precio"]
        platillo = Platillos(id, nombre, descripcion, precio)
        affected_rows = PlatilloModel.update_platillos(platillo)    
        if affected_rows == 1:
            return jsonify(platillo.to_json()), 200
        return jsonify({"message" : "No platillo updated"}), 404
    except Exception as ex: 
        return jsonify({"message" : str(ex)}), 500 


@main.route("/<string:id>", methods = ["DELETE"])
def delete_platillos(id):
    try: 
        platillo = Platillos(id)
        affected_rows = PlatilloModel.delete_platillos(platillo)
        if affected_rows == 1:
            return jsonify({"message" : "Platillo eliminado" }), 200
        return jsonify({"message" : "Platillo no eliminado"}), 404
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500
