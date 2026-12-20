"""Simple Flask service used to demonstrate a full CI/CD pipeline."""
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify(service="cloud-cicd-demo", status="running")

@app.route("/health")
def health():
    return jsonify(status="ok"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
