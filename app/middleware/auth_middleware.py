from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from jose import jwt
from app.database import SessionLocal
from app.models import User
from app.config import settings

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Получаем заголовок Authorization
        authorization = request.headers.get("Authorization")
        user = None

        print(f"DEBUG: Authorization header = {authorization}")  # Для отладки

        if authorization and authorization.startswith("Bearer "):
            # Извлекаем токен (убираем "Bearer " в начале)
            token = authorization.split(" ")[1]
            print(f"DEBUG: Token = {token[:50]}...")  # Для отладки

            try:
                # Декодируем токен
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
                email = payload.get("sub")
                print(f"DEBUG: Email from token = {email}")  # Для отладки

                if email:
                    # Ищем пользователя в БД
                    db = SessionLocal()
                    user = db.query(User).filter(User.email == email).first()
                    db.close()
                    print(f"DEBUG: User found = {user.email if user else None}")  # Для отладки
            except Exception as e:
                print(f"DEBUG: JWT decode error = {e}")  # Для отладки
                pass

        # Сохраняем пользователя в request.state
        request.state.user = user
        response = await call_next(request)
        return response