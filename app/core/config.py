import os

class Settings:
    APP_NAME: str = "aaaa"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./app.db")

settings = Settings()
