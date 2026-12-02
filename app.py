import sqlite3
from flask import Flask, render_template

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect("events.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    conn = get_db()
    events = conn.execute(
        "SELECT events.*, venues.name AS venue_name, venues.city AS city "
        "FROM events JOIN venues ON events.venue_id = venues.id "
        "ORDER BY start_date"
    ).fetchall()
    conn.close()
    return render_template("index.html", events=events)


if __name__ == "__main__":
    app.run(debug=True)