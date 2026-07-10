from flask import Blueprint, request, jsonify

from services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    response = AuthService.register(
        name=data["name"],
        email=data["email"],
        password=data["password"]
    )

    if response["success"]:
        return jsonify(response), 201

    return jsonify(response), 400
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    response = AuthService.login(
        email=data["email"],
        password=data["password"]
    )

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 401