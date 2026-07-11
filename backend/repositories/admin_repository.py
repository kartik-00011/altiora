from models.user import User
from models.trek import Trek
from models.booking import Booking


class AdminRepository:

    @staticmethod
    def get_all_users():
        return User.query.all()

    @staticmethod
    def get_all_treks():
        return Trek.query.all()

    @staticmethod
    def get_all_bookings():
        return Booking.query.all()

    @staticmethod
    def get_dashboard_stats():
        return {
            "users": User.query.count(),
            "treks": Trek.query.count(),
            "bookings": Booking.query.count()
        }
    
    @staticmethod
    def search_users(keyword):

        return User.query.filter(
            User.role == "USER",
            User.name.ilike(f"%{keyword}%")
        ).all()


    @staticmethod
    def search_staff(keyword):

        return User.query.filter(
            User.role == "STAFF",
            User.name.ilike(f"%{keyword}%")
        ).all()


    @staticmethod
    def search_treks(keyword):

        return Trek.query.filter(
            Trek.name.ilike(f"%{keyword}%")
        ).all()