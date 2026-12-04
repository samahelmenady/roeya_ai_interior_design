"""Health check and static frontend index routes."""

from __future__ import annotations

import os
from flask import Blueprint, current_app, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/")
def serve_index():
    static_folder = current_app.static_folder
    if static_folder and os.path.exists(os.path.join(static_folder, "index.html")):
        return current_app.send_static_file("index.html")
    return jsonify({"status": "ok", "message": "ROEYA API is running"})


@health_bp.get("/api/health")
def health():
    return jsonify({"status": "ok"})
