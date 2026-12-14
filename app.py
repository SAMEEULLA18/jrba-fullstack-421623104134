from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Votex Pro</h1><p>Secure online voting app is live.</p>"

@app.route("/api/health")
def health():
    return jsonify(status="ok")
