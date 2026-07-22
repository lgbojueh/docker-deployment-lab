import os
from datetime import datetime, timezone

from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="public")


@app.get("/")
def home():
    return send_from_directory("public", "index.html")


@app.get("/health")
def health():
    return jsonify(
        {
            "status": "healthy",
            "service": "Docker Deployment Lab",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    )


@app.get("/api/info")
def application_info():
    return jsonify(
        {
            "application": "Docker Deployment Lab",
            "backend": "Python and Flask",
            "frontend": "HTML, CSS and JavaScript",
            "containerized": True,
        }
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
