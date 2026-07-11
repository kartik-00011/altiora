from repositories.admin_repository import AdminRepository
from repositories.user_repository import UserRepository
from repositories.trek_repository import TrekRepository


from models.user import User
from security.password_hasher import PasswordHasher


class AdminService:

    @staticmethod
    def dashboard():

        stats = AdminRepository.get_dashboard_stats()

        return {
            "success": True,
            "stats": stats
        }
    

    @staticmethod
    def get_all_users():

      users = AdminRepository.get_all_users()

      data = []

      for user in users:
         data.append({
               "id": user.id,
               "name": user.name,
               "email": user.email,
               "role": user.role,
               "status": user.status
         })

      return {
         "success": True,
         "users": data
      }


    @staticmethod
    def get_all_treks():

      treks = AdminRepository.get_all_treks()

      data = []

      for trek in treks:
         data.append({
               "id": trek.id,
               "name": trek.name,
               "location": trek.location,
               "difficulty": trek.difficulty,
               "available_slots": trek.available_slots,
               "status": trek.status
         })

      return {
         "success": True,
         "treks": data
      }


    @staticmethod
    def get_all_bookings():

      bookings = AdminRepository.get_all_bookings()

      data = []

      for booking in bookings:
         data.append({
               "booking_id": booking.id,
               "user": booking.user.name,
               "trek": booking.trek.name,
               "status": booking.status,
               "booking_date": str(booking.booking_date)
         })

      return {
         "success": True,
         "bookings": data
      }
    

    @staticmethod
    def get_staff():

      staff = UserRepository.get_staff()

      data = []

      for member in staff:

         data.append({
               "id": member.id,
               "name": member.name,
               "email": member.email,
               "status": member.status
         })

      return {
         "success": True,
         "staff": data
      }
    
    @staticmethod
    def create_staff(name, email, password):

      existing_user = UserRepository.find_by_email(email)

      if existing_user:
         return {
               "success": False,
               "message": "Email already exists."
         }

      staff = User(
         name=name,
         email=email,
         password=PasswordHasher.hash_password(password),
         role="STAFF",
         status="ACTIVE"
      )

      UserRepository.create_staff(staff)

      return {
         "success": True,
         "message": "Staff created successfully."
      }
    

    @staticmethod
    def assign_staff(trek_id, staff_id):

      trek = TrekRepository.get_by_id(trek_id)

      if trek is None:
         return {
               "success": False,
               "message": "Trek not found."
         }

      staff = UserRepository.find_by_id(staff_id)

      if staff is None:
         return {
               "success": False,
               "message": "Staff not found."
         }

      if staff.role != "STAFF":
         return {
               "success": False,
               "message": "Selected user is not a staff member."
         }

      TrekRepository.assign_staff(trek, staff_id)

      return {
         "success": True,
         "message": "Staff assigned successfully."
      }
    

    @staticmethod
    def search_users(keyword):

      users = AdminRepository.search_users(keyword)

      data = []

      for user in users:
         data.append({
               "id": user.id,
               "name": user.name,
               "email": user.email,
               "status": user.status
         })

      return {
         "success": True,
         "users": data
      }
    


    @staticmethod
    def search_staff(keyword):

      staff = AdminRepository.search_staff(keyword)

      data = []

      for member in staff:
         data.append({
               "id": member.id,
               "name": member.name,
               "email": member.email,
               "status": member.status
         })

      return {
         "success": True,
         "staff": data
      }


    @staticmethod
    def search_treks(keyword):

      treks = AdminRepository.search_treks(keyword)

      data = []

      for trek in treks:
         data.append({
               "id": trek.id,
               "name": trek.name,
               "location": trek.location,
               "difficulty": trek.difficulty,
               "available_slots": trek.available_slots,
               "status": trek.status
         })

      return {
         "success": True,
         "treks": data
      }
    

    @staticmethod
    def change_user_status(user_id, status):

      user = UserRepository.find_by_id(user_id)

      if user is None:
         return {
               "success": False,
               "message": "User not found."
         }

      if user.role != "USER":
         return {
               "success": False,
               "message": "Selected account is not a user."
         }

      UserRepository.change_status(user, status)

      return {
         "success": True,
         "message": f"User {status.lower()} successfully."
      }
    


    @staticmethod
    def change_staff_status(staff_id, status):

      staff = UserRepository.find_by_id(staff_id)

      if staff is None:
         return {
               "success": False,
               "message": "Staff not found."
         }

      if staff.role != "STAFF":
         return {
               "success": False,
               "message": "Selected account is not a staff member."
         }

      UserRepository.change_status(staff, status)

      return {
         "success": True,
         "message": f"Staff {status.lower()} successfully."
      }