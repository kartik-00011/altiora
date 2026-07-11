from extensions import db
from models.trek import Trek


class TrekRepository:

    @staticmethod
    def save(trek):
        db.session.add(trek)
        db.session.commit()

    @staticmethod
    def get_all():
        return Trek.query.all()

    @staticmethod
    def get_by_id(trek_id):
        return Trek.query.get(trek_id)
    
    @staticmethod
    def update():
       db.session.commit()

    @staticmethod
    def delete(trek):
      db.session.delete(trek)
      db.session.commit()

    @staticmethod
    def save_changes():
        db.session.commit()


    @staticmethod
    def search(location=None, difficulty=None):

        query = Trek.query

        if location:
            query = query.filter(Trek.location.ilike(f"%{location}%"))

        if difficulty:
            query = query.filter(Trek.difficulty == difficulty)

        return query.all()
    

    @staticmethod
    def assign_staff(trek, staff_id):

        trek.assigned_staff_id = staff_id

        db.session.commit()
    
    @staticmethod
    def get_by_staff(staff_id):

        return Trek.query.filter_by(
            assigned_staff_id=staff_id
        ).all()
   