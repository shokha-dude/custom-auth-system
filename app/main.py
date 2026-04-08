import app
from app.middleware.auth_middleware import AuthMiddleware
app.add_middleware(AuthMiddleware)