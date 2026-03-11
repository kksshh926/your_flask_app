import os


class Config:
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", os.urandom(24).hex())

    DB_HOST = os.getenv("DB_HOST", "10.10.8.7")
    DB_USER = os.getenv("DB_USER", "flask_user")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "P@ssw0rd")
    DB_NAME = os.getenv("DB_NAME", "flask_auth_db")
    DB_CHARSET = "utf8mb4"