from security.password_hasher import PasswordHasher

password = "admin123"

hashed = PasswordHasher.hash_password(password)

print(hashed)

print(
    PasswordHasher.verify_password(
        "admin123",
        hashed
    )
)

print(
    PasswordHasher.verify_password(
        "wrongpassword",
        hashed
    )
)