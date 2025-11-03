from flask import Blueprint, jsonify, request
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
        return [platillo.to_json() for platillo in platillos]
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

@main.route("/<nombre>", methods = ["GET"])
def get_platillo(nombre):
    try:
        platillo = PlatilloModel.get_platillo(nombre)
        if platillo != None:
            return jsonify(platillo)
        else:
            return jsonify({}), 404
        
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500


@main.route("/add_platillos" , methods = ["POST"])
def add_platillos():
    try:
        print("Datos entrantes", request.json)
        nombre = request.json["nombre"]
        print(nombre)
        descripcion = request.json["descripcion"]
        print(descripcion)
        precio = request.json["precio"]
        print(precio)
        id = uuid.uuid4()
        print(id)
        platillo = Platillos (str(id), nombre, descripcion, precio)

        affected_rows = PlatilloModel.add_platillos(platillo)

        if affected_rows == 1:
            return jsonify(platillo.nombre)
        else:
            return jsonify({"message" : "Error on insert"}), 500
        

    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500
    
@main.route("/update_platillos/<nombre>", methods = ["PUT"])
def update_platillos(nombre):
    try:
        id = request.json["id"]
        descripcion = request.json["descripcion"]
        precio = request.json["precio"]
        platillo = Platillos(id, nombre, descripcion, precio)

        affected_rows = PlatilloModel.update_platillos(platillo)    

        if affected_rows == 1:
            return jsonify(platillo.nombre)
        else:
            return jsonify({"message" : "No platillo updated"}), 404

        return jsonify({})
    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500 


@main.route("/delete_platillos/<id>", methods = ["DELETE"])
def delete_platillos(id):
    try: 
        platillo = Platillos(id)

        affected_rows = PlatilloModel.delete_platillos(platillo)
        if affected_rows == 1:
            return jsonify(platillo.id)
        else: 
             return jsonify({"message" : "Error on insert"}), 404


    except Exception as ex:
        return jsonify({"message" : str(ex)}), 500

