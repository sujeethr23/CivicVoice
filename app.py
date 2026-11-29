
from flask import Flask, render_template, request, jsonify
import sqlite3
import uuid
import os
from datetime import datetime

app = Flask(__name__)

def get_db():
    db_path = os.getenv("DATABASE_PATH", "civicvoice.db")

    folder = os.path.dirname(db_path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT UNIQUE,
            description TEXT,
            category TEXT,
            status TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/track")
def track_page():
    return render_template("track.html")


@app.route("/track_complaint", methods=["POST"])
def track_complaint():
    data = request.get_json()
    complaint_id = data.get("complaint_id", "").strip()

    if not complaint_id:
        return jsonify({"error": "Please enter a complaint ID."}), 400

    conn = get_db()

    record = conn.execute(
        "SELECT complaint_id, description, category, status, created_at "
        "FROM complaints WHERE complaint_id = ?",
        (complaint_id,)
    ).fetchone()

    conn.close()

    if record is None:
        return jsonify({"error": "Complaint ID not found."}), 404

    return jsonify(dict(record))

@app.route("/complaints")
def complaints():
    conn = get_db()

    records = conn.execute(
        "SELECT * FROM complaints ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(row) for row in records])

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    description = data.get("description", "").strip()

    if not description:
        return jsonify({"error": "Please enter a complaint."}), 400

    text = description.lower()

    if any(word in text for word in ["garbage", "waste", "dustbin"]):
        category = "Garbage"
    elif any(word in text for word in ["water", "leak", "pipe"]):
        category = "Water"
    elif any(word in text for word in ["road", "pothole", "street"]):
        category = "Road"
    elif any(word in text for word in ["drainage", "drain", "sewage"]):
        category = "Drainage"
    elif any(word in text for word in ["light", "electricity", "power"]):
        category = "Electricity"
    else:
        category = "Other"

    complaint_id = "CV-" + uuid.uuid4().hex[:8].upper()

    conn = get_db()
    conn.execute("""
        INSERT INTO complaints
        (complaint_id, description, category, status, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        complaint_id,
        description,
        category,
        "Registered",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Complaint registered successfully!",
        "complaint_id": complaint_id,
        "category": category,
        "status": "Registered"
    })


@app.route("/update_status", methods=["POST"])
def update_status():
    data = request.get_json()

    complaint_id = data.get("complaint_id")
    status = data.get("status")

    allowed_statuses = ["Registered", "In Progress", "Resolved"]

    if status not in allowed_statuses:
        return jsonify({"error": "Invalid status"}), 400

    conn = get_db()

    conn.execute(
        "UPDATE complaints SET status = ? WHERE complaint_id = ?",
        (status, complaint_id)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Status updated successfully!"})


if __name__ == "__main__":
    create_table()
    app.run(host="0.0.0.0", port=5000, debug=False)