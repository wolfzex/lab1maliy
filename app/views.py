from app import app
from flask import jsonify
from datetime import datetime

@app.route("/")
def hello():
    return "Hello, user! Welcome to Lab 1!"

@app.route("/healthcheck")
def healthcheck():
    return jsonify({
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat()
    }), 200
