from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "SkillSpark Daily Render Server"

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/render", methods=["POST"])
def render():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "error",
            "message": "JSON data required"
        }), 400

    return jsonify({
        "status": "received",
        "message": "Render endpoint is connected",
        "note": "Actual video rendering is not configured yet"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
