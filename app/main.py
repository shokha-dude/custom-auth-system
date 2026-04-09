from fastapi import FastAPI
from app.routers import auth, users, permissions, mock_resources
from app.middleware.auth_middleware import AuthMiddleware

app = FastAPI(title="Auth System API", version="1.0")

app.add_middleware(AuthMiddleware)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(permissions.router)
app.include_router(mock_resources.router)

@app.get("/")
def root():
    return {"message": "Auth System API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}