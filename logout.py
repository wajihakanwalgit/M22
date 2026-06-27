from flask import Flask, request, session, jsonify, redirect, url_for

app = Flask(__name__)

# Secret key for session management
app.secret_key = "mysecretkey123"

# Dummy user database (for learning purpose)
users = {
    "admin": "1234",
    "user": "pass"
}

# -------------------------
# Home Route
# -------------------------
@app.route("/")
def home():
    if "user" in session:
        return jsonify({
            "message": "Logged in",
            "user": session["user"]
        })
    return jsonify({"message": "Not logged in"})

# -------------------------
# Login Route
# -------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    # Check credentials
    if username in users and users[username] == password:
        session["user"] = username
        return jsonify({
            "message": "Login successful",
            "user": username
        })

    return jsonify({"message": "Invalid credentials"}), 401

# -------------------------
# Logout Route
# -------------------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return jsonify({"message": "Logged out successfully"})

# -------------------------
# Run App
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)