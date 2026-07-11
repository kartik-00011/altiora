from datetime import datetime

from models.trek import Trek
from repositories.trek_repository import TrekRepository


class TrekService:

    @staticmethod
    def create_trek(data):

        start_date = datetime.strptime(
            data["start_date"],
            "%Y-%m-%d"
        ).date()

        end_date = datetime.strptime(
            data["end_date"],
            "%Y-%m-%d"
        ).date()

        trek = Trek(
            name=data["name"],
            location=data["location"],
            difficulty=data["difficulty"],
            duration=data["duration"],
            available_slots=data["available_slots"],
            start_date=start_date,
            end_date=end_date,
            description=data["description"],
            status="OPEN"
        )

        TrekRepository.save(trek)

        return {
            "success": True,
            "message": "Trek Created Successfully"
        }
    



    @staticmethod
    def get_all_treks():

      treks = TrekRepository.get_all()

      data = []

      for trek in treks:

         data.append({
               "id": trek.id,
               "name": trek.name,
               "location": trek.location,
               "difficulty": trek.difficulty,
               "duration": trek.duration,
               "available_slots": trek.available_slots,
               "status": trek.status
         })

      return {
         "success": True,
         "treks": data
      }
    

    @staticmethod
    def get_trek_by_id(trek_id):

      trek = TrekRepository.get_by_id(trek_id)

      if trek is None:
         return {
               "success": False,
               "message": "Trek not found"
         }

      return {
         "success": True,
         "trek": {
               "id": trek.id,
               "name": trek.name,
               "location": trek.location,
               "difficulty": trek.difficulty,
               "duration": trek.duration,
               "available_slots": trek.available_slots,
               "status": trek.status,
               "description": trek.description,
               "start_date": str(trek.start_date),
               "end_date": str(trek.end_date)
         }
      }
    

    @staticmethod
    def update_trek(trek_id, data):

      trek = TrekRepository.get_by_id(trek_id)

      if trek is None:
         return {
               "success": False,
               "message": "Trek not found"
         }

      trek.name = data["name"]
      trek.location = data["location"]
      trek.difficulty = data["difficulty"]
      trek.duration = data["duration"]
      trek.available_slots = data["available_slots"]
      trek.description = data["description"]

      trek.start_date = datetime.strptime(
         data["start_date"],
         "%Y-%m-%d"
      ).date()

      trek.end_date = datetime.strptime(
         data["end_date"],
         "%Y-%m-%d"
      ).date()

      TrekRepository.update()

      return {
         "success": True,
         "message": "Trek Updated Successfully"
      }
    


    @staticmethod
    def delete_trek(trek_id):

      trek = TrekRepository.get_by_id(trek_id)

      if trek is None:
         return {
               "success": False,
               "message": "Trek not found"
         }

      TrekRepository.delete(trek)

      return {
         "success": True,
         "message": "Trek Deleted Successfully"
      }
    


    @staticmethod
    def search(location=None, difficulty=None):

      treks = TrekRepository.search(location, difficulty)

      data = []

      for trek in treks:

         data.append({
               "id": trek.id,
               "name": trek.name,
               "location": trek.location,
               "difficulty": trek.difficulty,
               "duration": trek.duration,
               "available_slots": trek.available_slots,
               "status": trek.status
         })

      return {
         "success": True,
         "treks": data
      }


