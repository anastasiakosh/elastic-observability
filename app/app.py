from flask import Flask, request
import logging
import json
import time

app = Flask(__name__)

logging.basicConfig(
    filename="/app/logs/app.log",
    level=logging.INFO,
    format="%(message)s"
)

@app.route("/")
def home():
    log = {
        "path": "/",
        "status": 200,
        "message": "Home endpoint hit",
        "timestamp": time.time()
    }
    logging.info(json.dumps(log))
    return "Hello from Flask!"

@app.route("/error")
def error():
    log = {
        "path": "/error",
        "status": 500,
        "message": "Simulated error",
        "timestamp": time.time()
    }
    logging.error(json.dumps(log))
    return "Error simulated", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
