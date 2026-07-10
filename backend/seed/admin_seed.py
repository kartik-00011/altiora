from models.user import User
from repositories.user_repository import UserRepository
from security.password_hasher import PasswordHasher


def create_admin():

    admin = UserRepository.find_by_email("admin@altiora.com")

    if admin:
        print("ADMIN ALREADY EXISTS")
        return

    admin = User(
        name="System Admin",
        email="admin@altiora.com",
        password=PasswordHasher.hash_password("admin123"),
        role="ADMIN",
        status="ACTIVE"
    )

    UserRepository.save(admin)

    print("ADMIN CREATED")