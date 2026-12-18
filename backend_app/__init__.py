from flask import Flask
from .config import DevelopmentConfig, TestingConfig, ProductionConfig
from .extensions import db, migrate
from .routes import backend_bp

def create_app(config_name):
    app = Flask(__name__)

    if config_name == "development":
        app.config.from_object(DevelopmentConfig)
    elif config_name == "testing":
        app.config.from_object(TestingConfig)
    elif config_name == "production":
        app.config.from_object(ProductionConfig)
    else:
        raise ValueError(f"Unknown config name: {config_name}")

    print("ACTIVE DB URI:", app.config["SQLALCHEMY_DATABASE_URI"])
    print("JWT_SECRET length:", len(app.config.get("JWT_SECRET") or ""))

    app.register_blueprint(backend_bp)

    db.init_app(app)
    migrate.init_app(app, db)
    return app