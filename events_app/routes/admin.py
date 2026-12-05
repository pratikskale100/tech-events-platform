from datetime import date
from flask import (Blueprint, render_template, request, redirect,
                   url_for, flash, g)
from ..db import get_db
from .auth import admin_required

bp = Blueprint("admin", __name__, url_prefix="/admin")


def to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


@bp.route("/")
@admin_required
def dashboard():
    db = get_db()
    events = db.execute(
        "SELECT events.id, events.name, events.start_date, venues.city "
        "FROM events JOIN venues ON events.venue_id = venues.id "
        "ORDER BY events.start_date"
    ).fetchall()
    venues = db.execute(
        "SELECT id, name, city FROM venues ORDER BY city, name"
    ).fetchall()
    return render_template("admin/dashboard.html", events=events, venues=venues)


@bp.route("/venues/new", methods=["GET", "POST"])
@admin_required
def new_venue():
    if request.method == "POST":
        f = request.form
        name = f.get("name", "").strip()
        city = f.get("city", "").strip()
        if not name or not city:
            flash("Venue name and city are required.")
            return render_template("admin/venue_form.html", form=f)

        db = get_db()
        db.execute(
            "INSERT INTO venues (name, city, address, nearest_station, "
            "nearest_airport, how_to_reach, latitude, longitude) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (name, city, f.get("address", "").strip(),
             f.get("nearest_station", "").strip(),
             f.get("nearest_airport", "").strip(),
             f.get("how_to_reach", "").strip(),
             to_float(f.get("latitude")), to_float(f.get("longitude"))),
        )
        db.commit()
        flash("Venue added.")
        return redirect(url_for("admin.dashboard"))

    return render_template("admin/venue_form.html", form={})


@bp.route("/events/new", methods=["GET", "POST"])
@admin_required
def new_event():
    db = get_db()
    venues = db.execute(
        "SELECT id, name, city FROM venues ORDER BY city, name"
    ).fetchall()

    if request.method == "POST":
        f = request.form
        error = None
        website = f.get("website", "").strip()
        try:
            start = date.fromisoformat(f["start_date"])
            end = date.fromisoformat(f["end_date"])
            price = int(f.get("ticket_price") or 0)
            seats = int(f["total_seats"])
            venue_id = int(f["venue_id"])
        except (KeyError, ValueError):
            error = "Please fill in valid dates, numbers and a venue."
        else:
            if not f.get("name", "").strip():
                error = "Event name is required."
            elif end < start:
                error = "End date cannot be before the start date."
            elif seats < 1 or price < 0:
                error = "Seats must be at least 1 and price cannot be negative."
            elif website and not website.startswith(("http://", "https://")):
                error = "Website must start with http:// or https://"

        if error:
            flash(error)
            return render_template("admin/event_form.html",
                                   venues=venues, form=f)

        db.execute(
            "INSERT INTO events (name, description, category, start_date, "
            "end_date, ticket_price, total_seats, website, venue_id, status, "
            "last_checked, created_by) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'approved', ?, ?)",
            (f["name"].strip(), f.get("description", "").strip(),
             f.get("category", "").strip(), start.isoformat(), end.isoformat(),
             price, seats, website, venue_id, date.today().isoformat(),
             g.user["id"]),
        )
        db.commit()
        flash("Event added.")
        return redirect(url_for("admin.dashboard"))

    return render_template("admin/event_form.html", venues=venues, form={})