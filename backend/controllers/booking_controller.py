from flask import Blueprint, jsonify, request

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from services.booking_service import BookingService

booking_bp = Blueprint("bookings", __name__)


@booking_bp.route("/", methods=["POST"])
@jwt_required()
def book_trek():

    data = request.get_json()

    user_id = int(get_jwt_identity())

    response = BookingService.book_trek(
        user_id=user_id,
        trek_id=data["trek_id"]
    )

    if response["success"]:
        return jsonify(response), 201

    return jsonify(response), 400



@booking_bp.route("/my-bookings", methods=["GET"])
@jwt_required()
def my_bookings():

    user_id = int(get_jwt_identity())

    response = BookingService.my_bookings(user_id)

    return jsonify(response), 200



@booking_bp.route("/<int:booking_id>", methods=["DELETE"])
@jwt_required()
def cancel_booking(booking_id):

    user_id = int(get_jwt_identity())

    response = BookingService.cancel_booking(
        user_id,
        booking_id
    )

    if response["success"]:
        return jsonify(response), 200

    return jsonify(response), 400