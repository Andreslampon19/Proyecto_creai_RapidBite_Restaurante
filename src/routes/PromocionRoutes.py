from flask import Blueprint, jsonify, request
from src.models.entities.Promocion import Promocion
from src.models.PromocionModel import PromocionModel

main = Blueprint("promocion_blueprint", __name__)


@main.route("/", methods=["GET"])
def get_promociones():
    try:
        promociones = PromocionModel.get_promociones()
        return jsonify(promociones), 200
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["GET"])
def get_promocion(id):
    try:
        promocion = PromocionModel.get_promocion(id)
        if promocion:
            return jsonify(promocion), 200
        return jsonify({"message": "Promoción no encontrada"}), 404
    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/", methods=["POST"])
def create_promocion():
    try:
        data = request.get_json()

        promocion = Promocion(
            id=None,
            nombre=data.get("nombre"),
            descripcion=data.get("descripcion"),
            fecha_inicio=data.get("fecha_inicio"),
            fecha_fin=data.get("fecha_fin"),
            tipo_descuento=data.get("tipo_descuento"),
            valor=data.get("valor")
        )

        new_id = PromocionModel.create_promocion(promocion)
        promocion.id = new_id

        return jsonify(promocion.to_json()), 201

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["PUT"])
def update_promocion(id):
    try:
        data = request.get_json()

        promocion = Promocion(
            id=id,
            nombre=data.get("nombre"),
            descripcion=data.get("descripcion"),
            fecha_inicio=data.get("fecha_inicio"),
            fecha_fin=data.get("fecha_fin"),
            tipo_descuento=data.get("tipo_descuento"),
            valor=data.get("valor")
        )

        affected_rows = PromocionModel.update_promocion(promocion)

        if affected_rows == 1:
            return jsonify(promocion.to_json()), 200

        return jsonify({"message": "Promoción no actualizada"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500


@main.route("/<int:id>", methods=["DELETE"])
def delete_promocion(id):
    try:
        affected_rows = PromocionModel.delete_promocion(id)

        if affected_rows == 1:
            return jsonify({"message": "Promoción eliminada"}), 200

        return jsonify({"message": "Promoción no encontrada"}), 404

    except Exception as ex:
        return jsonify({"message": str(ex)}), 500
