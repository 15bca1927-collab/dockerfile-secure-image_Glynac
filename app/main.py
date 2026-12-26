import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify({
        "status": "ok",
        "uid": os.geteuid(),
        "user": os.environ.get("USER", "unknown"),
    })

@app.get("/healthz")
def healthz():
    return "ok", 200
