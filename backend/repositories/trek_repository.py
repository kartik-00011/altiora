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
   