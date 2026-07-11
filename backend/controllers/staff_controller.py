from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from services.staff_service import StaffService

staff_bp = Blueprint("staff", __name__)


@staff_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():

    if get_jwt()["role"] != "STAFF":
        return jsonify({
            "success": False,
            "message": "Only Staff can access."
        }), 403

    staff_id = int(get_jwt_identity())

    response = StaffService.dashboard(staff_id)

    return jsonify(response), 200



@staff_bp.route("/treks/<int:trek_id>", methods=["PUT"])
@jwt_required()
def update_trek(trek_id):

    if get_jwt()["role"] != "STAFF":
        return jsonify({
            "success": False,
            "message": "Only Staff can update treks."
        }), 403

    staff_id = int(get_jwt_identity())

    data = request.get_json()

    response = StaffService.update_trek(
        trek_id=trek_id,
        staff_id=staff_id,
        status=data["status"],
        available_slots=data["available_slots"]
    )

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 400



@staff_bp.route("/treks/<int:trek_id>/participants", methods=["GET"])
@jwt_required()
def participants(trek_id):

    if get_jwt()["role"] != "STAFF":
        return jsonify({
            "success": False,
            "message": "Only Staff can access."
        }), 403

    staff_id = int(get_jwt_identity())

    response = StaffService.participants(
        trek_id,
        staff_id
    )

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 400