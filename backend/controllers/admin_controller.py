from flask import Blueprint, jsonify
from flask import request

from flask_jwt_extended import (
    jwt_required,
    get_jwt
)

from services.admin_service import AdminService

admin_bp = Blueprint("admin", __name__)




@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():

    claims = get_jwt()

    if claims["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access dashboard."
        }), 403

    response = AdminService.dashboard()

    return jsonify(response), 200



@admin_bp.route("/users", methods=["GET"])
@jwt_required()
def get_users():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    return jsonify(AdminService.get_all_users()), 200


@admin_bp.route("/treks", methods=["GET"])
@jwt_required()
def get_treks():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    return jsonify(AdminService.get_all_treks()), 200


@admin_bp.route("/bookings", methods=["GET"])
@jwt_required()
def get_bookings():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    return jsonify(AdminService.get_all_bookings()), 200



@admin_bp.route("/staff", methods=["GET"])
@jwt_required()
def get_staff():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    return jsonify(AdminService.get_staff()), 200



@admin_bp.route("/staff", methods=["POST"])
@jwt_required()
def create_staff():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can create staff."
        }), 403

    data = request.get_json()

    response = AdminService.create_staff(
        name=data["name"],
        email=data["email"],
        password=data["password"]
    )

    if response["success"]:
        return jsonify(response), 201

    return jsonify(response), 400



@admin_bp.route("/assign-staff", methods=["PUT"])
@jwt_required()
def assign_staff():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can assign staff."
        }), 403

    data = request.get_json()

    response = AdminService.assign_staff(
        trek_id=data["trek_id"],
        staff_id=data["staff_id"]
    )

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 400



@admin_bp.route("/search/users", methods=["GET"])
@jwt_required()
def search_users():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    keyword = request.args.get("q", "")

    return jsonify(
        AdminService.search_users(keyword)
    ), 200




@admin_bp.route("/search/staff", methods=["GET"])
@jwt_required()
def search_staff():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    keyword = request.args.get("q", "")

    return jsonify(
        AdminService.search_staff(keyword)
    ), 200



@admin_bp.route("/search/treks", methods=["GET"])
@jwt_required()
def search_treks():

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    keyword = request.args.get("q", "")

    return jsonify(
        AdminService.search_treks(keyword)
    ), 200


@admin_bp.route("/users/<int:user_id>/status", methods=["PUT"])
@jwt_required()
def change_user_status(user_id):

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    data = request.get_json()

    response = AdminService.change_user_status(
        user_id=user_id,
        status=data["status"]
    )

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 400




@admin_bp.route("/staff/<int:staff_id>/status", methods=["PUT"])
@jwt_required()
def change_staff_status(staff_id):

    if get_jwt()["role"] != "ADMIN":
        return jsonify({
            "success": False,
            "message": "Only Admin can access."
        }), 403

    data = request.get_json()

    response = AdminService.change_staff_status(
        staff_id,
        data["status"]
    )

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 400