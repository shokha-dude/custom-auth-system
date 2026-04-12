import hashlib
from app.database import SessionLocal
from app.models import User

db = SessionLocal()
user = db.query(User).filter(User.email == "admin@example.com").first()

print(f"Email: {user.email}")
print(f"Stored hash: {user.hashed_password}")

# Проверяем хэш пароля "admin123"
test_hash = hashlib.sha256("admin123".encode()).hexdigest()
print(f"Hash of 'admin123': {test_hash}")
print(f"Match: {user.hashed_password == test_hash}")

db.close()