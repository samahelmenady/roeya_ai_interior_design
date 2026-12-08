"""ROEYA Flask application factory and entrypoint."""

from __future__ import annotations

import os
import sys

# Ensure project root is importable whether launched as `python backend/app.py`
# or via `backend.index` / WSGI.
_BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
_ROOT_DIR = os.path.dirname(_BACKEND_DIR)
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)

from flask import Flask, request
from flask_cors import CORS

from backend.api.design_routes import design_bp
from backend.api.furniture_routes import furniture_bp
from backend.api.health_routes import health_bp
from backend.core.config import FRONTEND_DIR, load_env
from backend.core.logging import configure_logging


def create_app() -> Flask:
    """Create and configure the ROEYA Flask application."""
    load_env()
    configure_logging()

    static_folder = FRONTEND_DIR if os.path.exists(FRONTEND_DIR) else None
    application = Flask(__name__, static_folder=static_folder, static_url_path="")
    application.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0
    CORS(application)

    @application.after_request
    def _disable_asset_cache(response):
        path = request.path.lower()
        if path == "/" or path.endswith((".html", ".js", ".css")):
            response.headers["Cache-Control"] = "no-store, must-revalidate"
            response.headers["Pragma"] = "no-cache"
        return response

    application.register_blueprint(health_bp)
    application.register_blueprint(design_bp)
    application.register_blueprint(furniture_bp)

    return application


app = create_app()


if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "0") == "1"
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("PORT", os.getenv("FLASK_PORT", "5000")))
    app.run(host=host, port=port, debug=debug)
