from repositories.trek_repository import TrekRepository
from repositories.booking_repository import BookingRepository

class StaffService:

    @staticmethod
    def dashboard(staff_id):

        treks = TrekRepository.get_by_staff(staff_id)

        data = []

        for trek in treks:

            data.append({
                "id": trek.id,
                "name": trek.name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "status": trek.status,
                "available_slots": trek.available_slots
            })

        return {
            "success": True,
            "treks": data
        }
    

    @staticmethod
    def update_trek(trek_id, staff_id, status, available_slots):

        trek = TrekRepository.get_by_id(trek_id)

        print("JWT Staff ID:", staff_id, type(staff_id))
        print("Assigned Staff ID:", trek.assigned_staff_id, type(trek.assigned_staff_id))
        print("Equal?", trek.assigned_staff_id == staff_id)


        if trek is None:
            return {
                "success": False,
                "message": "Trek not found."
            }

        if trek.assigned_staff_id != staff_id:
            return {
                "success": False,
                "message": "This trek is not assigned to you."
            }

        trek.status = status
        trek.available_slots = available_slots

        TrekRepository.save_changes()

        return {
            "success": True,
            "message": "Trek updated successfully."
        }
    


    @staticmethod
    def participants(trek_id, staff_id):

        trek = TrekRepository.get_by_id(trek_id)

        if trek is None:
            return {
                "success": False,
                "message": "Trek not found."
            }

        if trek.assigned_staff_id != staff_id:
            return {
                "success": False,
                "message": "Not your trek."
            }

        bookings = BookingRepository.get_by_trek(trek_id)

        data = []

        for booking in bookings:

            data.append({
                "booking_id": booking.id,
                "user_id": booking.user.id,
                "name": booking.user.name,
                "email": booking.user.email,
                "status": booking.status
            })

        return {
            "success": True,
            "participants": data
        }