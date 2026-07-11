from models.user import User
from extensions import db


class UserRepository:

    @staticmethod
    def find_by_email(email):
        return User.query.filter_by(email=email).first()


    @staticmethod
    def save(user):
        db.session.add(user)
        db.session.commit()

    @staticmethod
    def get_staff():

        return User.query.filter_by(role="STAFF").all()
    

    @staticmethod
    def create_staff(user):

        UserRepository.save(user)

    @staticmethod
    def find_by_id(user_id):

        return User.query.get(user_id)
    
    @staticmethod
    def update():

        db.session.commit()

    @staticmethod
    def change_status(user, status):

        user.status = status
        db.session.commit()