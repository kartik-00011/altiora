from models.user import User
from repositories.user_repository import UserRepository
from security.password_hasher import PasswordHasher
from flask_jwt_extended import create_access_token


class AuthService:

    @staticmethod
    def register(name, email, password):

        existing_user = UserRepository.find_by_email(email)

        if existing_user:
            return {
                "success": False,
                "message": "Email already registered."
            }

        hashed_password = PasswordHasher.hash_password(password)

        new_user = User(
            name=name,
            email=email,
            password=hashed_password,
            role="USER",
            status="ACTIVE"
        )

        UserRepository.save(new_user)

        return {
            "success": True,
            "message": "Registration Successful."
        }
    
    @staticmethod
    def login(email, password):

      user = UserRepository.find_by_email(email)

      if not user:
         return {
               "success": False,
               "message": "Invalid Email or Password"
         }
      
      if user.status != "ACTIVE":
        return {
            "success": False,
            "message": "Account is inactive. Please contact the administrator."
        }

      if not PasswordHasher.verify_password(password, user.password):
         return {
               "success": False,
               "message": "Invalid Email or Password"
         }
      
      

      access_token = create_access_token(
         identity=str(user.id),
         additional_claims={
               "role": user.role
         }
      )

      return {
         "success": True,
         "message": "Login Successful",
         "access_token": access_token,
         "user": {
               "id": user.id,
               "name": user.name,
               "email": user.email,
               "role": user.role
         }
      }
    

    @staticmethod
    def update_profile(user_id, data):

        user = UserRepository.find_by_id(user_id)

        if user is None:
            return {
                "success": False,
                "message": "User not found."
            }

        if "name" in data:
            user.name = data["name"]

        if "contact" in data:
            user.contact = data["contact"]

        UserRepository.update()

        return {
            "success": True,
            "message": "Profile updated successfully."
        }