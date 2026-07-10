from models.booking import Booking
from repositories.booking_repository import BookingRepository
from repositories.trek_repository import TrekRepository


class BookingService:

    @staticmethod
    def book_trek(user_id, trek_id):

        trek = TrekRepository.get_by_id(trek_id)

        if trek is None:
            return {
                "success": False,
                "message": "Trek not found"
            }

        if trek.status != "OPEN":
            return {
                "success": False,
                "message": "Trek is not open for booking"
            }

        if trek.available_slots <= 0:
            return {
                "success": False,
                "message": "No slots available"
            }

        booking = Booking(
            user_id=user_id,
            trek_id=trek_id
        )

        BookingRepository.save(booking)

        trek.available_slots -= 1

        TrekRepository.save_changes()

        return {
            "success": True,
            "message": "Trek booked successfully"
        }
    


    @staticmethod
    def my_bookings(user_id):

      bookings = BookingRepository.get_by_user(user_id)

      data = []

      for booking in bookings:

         data.append({
               "booking_id": booking.id,
               "booking_date": str(booking.booking_date),
               "status": booking.status,

               "trek": {
                  "id": booking.trek.id,
                  "name": booking.trek.name,
                  "location": booking.trek.location,
                  "difficulty": booking.trek.difficulty,
                  "duration": booking.trek.duration
               }
         })

      return {
         "success": True,
         "bookings": data
      }
    



    @staticmethod
    def cancel_booking(user_id, booking_id):

      booking = BookingRepository.get_by_id(booking_id)

      if booking is None:
         return {
               "success": False,
               "message": "Booking not found"
         }

      if booking.user_id != user_id:
         return {
               "success": False,
               "message": "Unauthorized"
         }

      trek = booking.trek

      trek.available_slots += 1

      TrekRepository.save_changes()

      BookingRepository.delete(booking)

      return {
         "success": True,
         "message": "Booking cancelled successfully"
      }