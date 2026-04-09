from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESSS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = "postgresql:user:pass@localhost/dbname"

    class Config:
        env_file = ".env"

settings = Settings()