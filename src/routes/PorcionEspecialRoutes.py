from flask import Blueprint, jsonify, request
from src.models.entities.PorcionEspecial import PorcionEspecial
from src.models.PorcionEspecialModel import PorcionEspecialModel

main = Blueprint("porcion_blueprint", __name__)

@main.route("/", methods=["GET"])
def get_porciones():
    try:
        porciones = PorcionEspecialModel.get_porciones()
        return [porcion.to_json() for porcion in porciones]
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
