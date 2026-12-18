import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Trust DATABASE_URL as-is: it should already be a full URI
    # (sqlite:///... or postgresql://...). None if it isn't set.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Read from the environment; None if missing (fine for now).
    JWT_SECRET = os.environ.get("JWT_SECRET")
    JWT_ALGORITHM = "HS256"
    TOKEN_TTL_MINUTES = 60

    CACHE_TYPE = "SimpleCache"
    CACHE_DEFAULT_TIMEOUT = 300  # seconds



class DevelopmentConfig(Config):
    # Only environment with a fallback.
    SQLALCHEMY_DATABASE_URI = (
        os.environ.get("DATABASE_URL") or "sqlite:///instance/dev.db"
    )


class TestingConfig(Config):
    TESTING = True


class ProductionConfig(Config):
    pass