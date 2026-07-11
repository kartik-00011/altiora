from flask import Blueprint, request, jsonify

from services.trek_service import TrekService
from flask_jwt_extended import jwt_required, get_jwt


from flask import request


trek_bp = Blueprint("treks", __name__)


@trek_bp.route("/", methods=["POST"])
@jwt_required()
def create_trek():
    claims = get_jwt()

    if claims["role"] != "ADMIN":
      return jsonify({
         "success": False,
         "message": "Only Admin can create treks."
      }), 403

    data = request.get_json()

    response = TrekService.create_trek(data)

    return jsonify(response), 201



@trek_bp.route("/", methods=["GET"])
def get_all_treks():

    response = TrekService.get_all_treks()

    return jsonify(response), 200



@trek_bp.route("/<int:trek_id>", methods=["GET"])
def get_trek(trek_id):

    response = TrekService.get_trek_by_id(trek_id)

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 404



@staticmethod
def update():
    db.session.commit()



@trek_bp.route("/<int:trek_id>", methods=["PUT"])
@jwt_required()
def update_trek(trek_id):

    claims = get_jwt()

    if claims["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can update treks."
        }), 403

    data = request.get_json()

    response = TrekService.update_trek(trek_id, data)

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 404




@trek_bp.route("/<int:trek_id>", methods=["DELETE"])
@jwt_required()
def delete_trek(trek_id):

    claims = get_jwt()

    if claims["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can delete treks."
        }), 403

    response = TrekService.delete_trek(trek_id)

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 404



@trek_bp.route("/search", methods=["GET"])
@jwt_required()
def search_treks():

    location = request.args.get("location")
    difficulty = request.args.get("difficulty")

    response = TrekService.search(
        location=location,
        difficulty=difficulty
    )

    return jsonify(response), 200