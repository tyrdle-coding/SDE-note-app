from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

NOTES_FILE = os.environ.get("NOTES_FILE", "notes.json")
APP_TITLE = os.environ.get("APP_TITLE", "Notes App")

def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r") as f:
            return json.load(f)
    return []

def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=2)

@app.route("/")
def index():
    notes = load_notes()
    notes.sort(key=lambda x: x["created_at"], reverse=True)
    return render_template("index.html", notes=notes, title=APP_TITLE)

@app.route("/add", methods=["POST"])
def add_note():
    notes = load_notes()
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()
    if content:
        note = {
            "id": int(datetime.now().timestamp() * 1000),
            "title": title or "Untitled",
            "content": content,
            "created_at": datetime.now().isoformat()
        }
        notes.append(note)
        save_notes(notes)
    return redirect(url_for("index"))

@app.route("/delete/<int:note_id>", methods=["POST"])
def delete_note(note_id):
    notes = load_notes()
    notes = [n for n in notes if n["id"] != note_id]
    save_notes(notes)
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)