from flask import Blueprint

backend_bp = Blueprint("backend", __name__)

@backend_bp.get("/health")
def health():
    return {"status": "ok", "service": "backend"}, 200