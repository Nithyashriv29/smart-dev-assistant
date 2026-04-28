import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

from agents.dev_agent import handle_query

app = Flask(__name__)
CORS(app)  # ✅ allow frontend calls

# -------------------------------
# CONFIG
# -------------------------------
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# TEMP storage (can upgrade to DB later)
chat_store = []

# -------------------------------
# PAGE ROUTES
# -------------------------------
@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

@app.route("/chat")
def chat():
    return render_template("chat.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/upload")
def upload_page():
    return render_template("fileUpload.html")

@app.route("/history")
def history_page():
    formatted_history = []

    for chat in chat_store:
        formatted_history.append({
            "role": "user",
            "content": chat["user"],
            "timestamp": "Now"
        })
        formatted_history.append({
            "role": "assistant",
            "content": chat["bot"],
            "timestamp": "Now"
        })

    return render_template("chatHistory.html", chat_history=formatted_history)

# -------------------------------
# 🔥 CHAT API
# -------------------------------
@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No data received"}), 400

        user_input = data.get("message")

        if not user_input:
            return jsonify({"error": "No input provided"}), 400

        print("User:", user_input)

        # 🔥 AI CALL
        response = handle_query(user_input)

        if not response:
            response = "No response generated."

        # Store chat
        chat_store.append({
            "user": user_input,
            "bot": response
        })

        return jsonify({
            "response": response
        }), 200

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "error": "Internal server error",
            "details": str(e)
        }), 500


# -------------------------------
# FILE UPLOAD
# -------------------------------
@app.route("/upload_file", methods=["POST"])
def upload_file():
    try:
        file = request.files.get("file")

        if not file:
            return jsonify({"error": "No file uploaded"}), 400

        # ✅ basic validation
        if not file.filename.endswith((".py", ".txt", ".js", ".json")):
            return jsonify({"error": "Unsupported file type"}), 400

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        prompt = f"""
Fix errors in this code and return corrected version:

{content}
"""

        result = handle_query(prompt)

        return jsonify({
            "filename": file.filename,
            "result": result
        }), 200

    except Exception as e:
        return jsonify({
            "error": "File processing failed",
            "details": str(e)
        }), 500


# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)