from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

PASSWORD = "tajneheslo"

def get_db():
    conn = sqlite3.connect("materials.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.post("/login")
def login():
    data = request.json
    if not data or data.get("password") != PASSWORD:
        return jsonify({"success": False}), 401
    return jsonify({"success": True})

@app.get("/material/<code>")
def material(code):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM materials WHERE id=?", (code,))
    row = cur.fetchone()
    conn.close()

    if row:
        return jsonify(dict(row))
    return jsonify({"error": "not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
