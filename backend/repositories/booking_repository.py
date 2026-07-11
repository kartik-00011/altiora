from extensions import db
from models.booking import Booking


class BookingRepository:

    @staticmethod
    def save(booking):
        db.session.add(booking)
        db.session.commit()

    @staticmethod
    def get_by_user(user_id):
        return Booking.query.filter_by(user_id=user_id).all()

    @staticmethod
    def get_by_id(booking_id):
        return Booking.query.get(booking_id)
    

    @staticmethod
    def delete(booking):
      db.session.delete(booking)
      db.session.commit()


    @staticmethod
    def get_by_trek(trek_id):

        return Booking.query.filter_by(
            trek_id=trek_id
        ).all()