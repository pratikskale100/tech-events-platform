from flask import (Blueprint, render_template, request, redirect,
                   url_for, flash, g, abort)
from ..db import get_db
from .auth import login_required

bp = Blueprint("bookings", __name__)

MAX_SEATS_PER_BOOKING = 5


@bp.route("/event/<int:event_id>/book", methods=["POST"])
@login_required
def book(event_id):
    back = url_for("events.event_detail", event_id=event_id)

    try:
        seats = int(request.form["seats"])
    except (KeyError, ValueError):
        flash("Please enter a valid number of seats.")
        return redirect(back)

    if seats < 1 or seats > MAX_SEATS_PER_BOOKING:
        flash(f"You can book 1 to {MAX_SEATS_PER_BOOKING} seats at a time.")
        return redirect(back)

    db = get_db()
    # Lock the database so two people can't take the last seat together.
    db.execute("BEGIN IMMEDIATE")

    event = db.execute(
        "SELECT total_seats FROM events WHERE id = ?", (event_id,)
    ).fetchone()
    if event is None:
        db.rollback()
        abort(404)

    booked = db.execute(
        "SELECT COALESCE(SUM(seats), 0) FROM bookings WHERE event_id = ?",
        (event_id,),
    ).fetchone()[0]
    seats_left = event["total_seats"] - booked

    if seats > seats_left:
        db.rollback()
        flash(f"Only {seats_left} seat(s) left.")
    else:
        db.execute(
            "INSERT INTO bookings (user_id, event_id, seats) VALUES (?, ?, ?)",
            (g.user["id"], event_id, seats),
        )
        db.commit()
        flash(f"Booked {seats} seat(s)!")

    return redirect(back)


@bp.route("/my-bookings")
@login_required
def my_bookings():
    rows = get_db().execute(
        "SELECT bookings.seats, bookings.booked_at, events.id AS event_id, "
        "events.name, events.start_date, venues.city "
        "FROM bookings "
        "JOIN events ON bookings.event_id = events.id "
        "JOIN venues ON events.venue_id = venues.id "
        "WHERE bookings.user_id = ? "
        "ORDER BY bookings.booked_at DESC",
        (g.user["id"],),
    ).fetchall()
    return render_template("my_bookings.html", bookings=rows)