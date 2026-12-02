from datetime import date
from flask import Blueprint, render_template, abort
from ..db import get_db

bp = Blueprint("events", __name__)


@bp.route("/")
def home():
    events = get_db().execute(
        "SELECT events.*, venues.name AS venue_name, venues.city AS city "
        "FROM events JOIN venues ON events.venue_id = venues.id "
        "ORDER BY start_date"
    ).fetchall()
    return render_template("index.html", events=events)


@bp.route("/event/<int:event_id>")
def event_detail(event_id):
    db = get_db()
    event = db.execute(
        "SELECT events.*, venues.name AS venue_name, venues.city AS city, "
        "venues.address, venues.nearest_station, venues.nearest_airport, "
        "venues.how_to_reach "
        "FROM events JOIN venues ON events.venue_id = venues.id "
        "WHERE events.id = ?",
        (event_id,),
    ).fetchone()
    if event is None:
        abort(404)

    booked = db.execute(
        "SELECT COALESCE(SUM(seats), 0) FROM bookings WHERE event_id = ?",
        (event_id,),
    ).fetchone()[0]

    start = date.fromisoformat(event["start_date"])
    end = date.fromisoformat(event["end_date"])
    days = (end - start).days + 1

    return render_template(
        "event.html",
        event=event,
        days=days,
        seats_left=event["total_seats"] - booked,
    )