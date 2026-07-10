from models.user import User
from repositories.user_repository import UserRepository
from security.password_hasher import PasswordHasher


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