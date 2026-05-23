from flask import Flask, request, jsonify
from services.data_loader import load_profiles
from services.pitch_service import generate_pitch
from services.chat_service import chat_with_context
from flask import send_from_directory

app = Flask(__name__)

# Load profiles once
profiles = load_profiles()

# ✅ API 1: Get all client names (for dropdown)
@app.route("/clients", methods=["GET"])
def get_clients():
    return jsonify(list(profiles.keys()))

# ✅ API 2: Generate pitch
@app.route("/generate-pitch", methods=["POST"])
def generate():
    data = request.json
    client_name = data.get("client_name")

    if client_name not in profiles:
        return jsonify({"error": "Client not found"}), 404

    profile = profiles[client_name]

    pitch = generate_pitch(profile)

    return jsonify({
        "client_name": client_name,
        "pitch": pitch
    })

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json

    client_name = data.get("client_name")
    query = data.get("query")
    pitch = data.get("pitch")

    if client_name not in profiles:
        return jsonify({"error": "Client not found"}), 404

    profile = profiles[client_name]

    response = chat_with_context(client_name, profile, pitch, query)

    return jsonify({"response": response})

@app.route("/")
def home():
    return send_from_directory("static", "index.html")

# Run server
if __name__ == "__main__":
    app.run(debug=True)

if __name__ == "__main__":
    import webbrowser
    import threading

    def open_browser():
        webbrowser.open("http://127.0.0.1:5000")

    threading.Timer(1, open_browser).start()

    app.run(debug=False)