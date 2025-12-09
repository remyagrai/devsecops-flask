from flask import Flask, jsonify, request

app = Flask(__name__)
app.secret_key = "secret-key"  # <-- insecure (good for scanning)

USERS = {"admin": "password123"}

NOTES = []

@app.route("/")
def home():
    return {"message": "DevSecOps API Running"}

@app.route("/auth/login", methods=["POST"])
def login():
    data = request.json
    u = data.get("username")
    p = data.get("password")

    if u in USERS and USERS[u] == p:
        return {"token": "fake-jwt"}, 200
    return {"error": "Invalid"}, 401

@app.route("/notes", methods=["GET", "POST"])
def notes():
    if request.method == "GET":
        return jsonify(NOTES)

    data = request.json
    text = data.get("text")

    NOTES.append({"id": len(NOTES)+1, "text": text})
    return {"message": "added"}, 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
