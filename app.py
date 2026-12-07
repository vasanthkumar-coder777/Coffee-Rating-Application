from flask import Flask, jsonify, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).parent / "coffee.db"

COFFEES = [
    ("Ethiopian Yirgacheffe", "Bright, floral and citrusy with a clean finish.", "☕"),
    ("Sumatra Mandheling", "Rich, earthy and full-bodied with a smooth finish.", "🫘"),
    ("Cold Brew Nitro", "Smooth, creamy cold brew with a naturally sweet taste.", "🧊"),
    ("Vanilla Latte", "Espresso blended with steamed milk and vanilla.", "🥛"),
    ("Mexican Chiapas", "Balanced coffee with chocolate and nutty notes.", "🍫"),
    ("Classic Cappuccino", "A bold espresso topped with silky milk foam.", "☕"),
]

def connect_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with connect_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                description TEXT NOT NULL,
                icon TEXT NOT NULL,
                votes INTEGER NOT NULL DEFAULT 0
            )
        """)
        count = db.execute("SELECT COUNT(*) FROM items").fetchone()[0]
        if count == 0:
            db.executemany(
                "INSERT INTO items (name, description, icon, votes) VALUES (?, ?, ?, 0)",
                COFFEES
            )

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/items")
def get_items():
    with connect_db() as db:
        rows = db.execute(
            "SELECT id, name, description, icon, votes FROM items ORDER BY votes DESC, name ASC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])

@app.post("/api/items/<int:item_id>/vote")
def vote(item_id):
    with connect_db() as db:
        cursor = db.execute(
            "UPDATE items SET votes = votes + 1 WHERE id = ?",
            (item_id,)
        )
        if cursor.rowcount == 0:
            return jsonify({"error": "Coffee item not found"}), 404
        row = db.execute(
            "SELECT id, name, description, icon, votes FROM items WHERE id = ?",
            (item_id,)
        ).fetchone()
    return jsonify(dict(row))

@app.errorhandler(404)
def not_found(error):
    if "/api/" in getattr(error, "description", ""):
        return jsonify({"error": "Not found"}), 404
    return error

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
