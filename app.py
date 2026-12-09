import os
import re
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
CORS(app)

# MongoDB Atlas Connection
MONGODB_URI = os.environ.get(
    "MONGODB_URI", 
    "mongodb+srv://kalpna:xjbiZnAIbVLUTRnj@cluster0.eqwffvd.mongodb.net/loginformreact"
)

client = MongoClient(MONGODB_URI)
db = client["loginformreact"]
users_col = db["chat_users"]       # Login details ke liye
messages_col = db["private_chats"] # Messages ke liye

# Home page par templates/loginform.html khulega
@app.route("/")
def home():
    return send_from_directory("templates", "loginform.html")

# Clean URL /chatbox par chatbox.html khulega
@app.route("/chatbox")
def chatbox_page():
    return send_from_directory("templates", "chatbox.html")

# Baaki saari HTML, CSS, aur JS files templates folder se load hongi
@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory("templates", filename)

# 1. Login Form Save Karne ki API
@app.route("/api/login", methods=["POST"])
def login_user():
    data = request.json
    users_col.insert_one({
        "myName": (data.get("myName") or "").strip(),
        "myEmail": (data.get("myEmail") or "").strip().lower(),
        "myPassword": data.get("myPassword"),
        "friendName": (data.get("friendName") or "").strip(),
        "friendEmail": (data.get("friendEmail") or "").strip().lower()
    })
    return jsonify({"status": "success"})

# 2. Private Messages Lane ki API (Case-Insensitive Match)
@app.route("/api/messages", methods=["GET"])
def get_messages():
    me = (request.args.get("me") or "").strip()
    friend = (request.args.get("friend") or "").strip()

    me_regex = {"$regex": f"^{re.escape(me)}$", "$options": "i"}
    friend_regex = {"$regex": f"^{re.escape(friend)}$", "$options": "i"}

    query = {
        "$or": [
            {"senderEmail": me_regex, "receiverEmail": friend_regex},
            {"senderEmail": friend_regex, "receiverEmail": me_regex}
        ]
    }

    messages = []
    for msg in messages_col.find(query):
        messages.append({
            "id": str(msg["_id"]),
            "senderName": msg.get("senderName"),
            "senderEmail": msg.get("senderEmail"),
            "text": msg.get("text"),
            "time": msg.get("time")
        })
    return jsonify(messages)

# 3. Naya Message Save Karne ki API
@app.route("/api/messages", methods=["POST"])
def send_message():
    data = request.json
    messages_col.insert_one({
        "senderName": (data.get("senderName") or "").strip(),
        "senderEmail": (data.get("senderEmail") or "").strip().lower(),
        "receiverEmail": (data.get("receiverEmail") or "").strip().lower(),
        "text": data.get("text"),
        "time": data.get("time")
    })
    return jsonify({"status": "saved"})

# 4. Message Delete Karne ki API
@app.route("/api/messages/<msg_id>", methods=["DELETE"])
def delete_message(msg_id):
    messages_col.delete_one({"_id": ObjectId(msg_id)})
    return jsonify({"status": "deleted"})

if __name__ == "__main__":
    app.run(port=5000, debug=False)
