import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "secret")

    REDIS_URL = os.getenv(
        "REDIS_URL",
        "redis://redis:6379/0"
    )

    UPLOAD_FOLDER = "uploads"
    PROCESSED_FOLDER = "processed"