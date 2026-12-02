import sqlite3

conn = sqlite3.connect("events.db")
cur = conn.cursor()

if cur.execute("SELECT COUNT(*) FROM events").fetchone()[0] > 0:
    print("Sample data is already there.")
    conn.close()
    raise SystemExit

venues = [
    ("Sample Convention Centre", "Nagpur", "Sample Road", "Nagpur Junction",
     "Dr. Babasaheb Ambedkar International Airport",
     "About 20 minutes from the station by auto or cab."),
    ("Sample Tech Hall", "Pune", "Sample Street", "Pune Junction",
     "Pune Airport", "About 25 minutes from the station by cab."),
]
cur.executemany(
    "INSERT INTO venues (name, city, address, nearest_station, "
    "nearest_airport, how_to_reach) VALUES (?,?,?,?,?,?)", venues)

events = [
    ("Sample Cloud Summit", "A sample event about cloud computing.", "Cloud",
     "2027-02-10", "2027-02-12", 500, 200, "https://example.com", 1),
    ("Sample AI Conference", "A sample event about AI.", "AI",
     "2027-03-05", "2027-03-06", 0, 150, "https://example.com", 2),
    ("Sample Web Dev Meetup", "A sample event for web developers.", "Web",
     "2027-01-20", "2027-01-20", 0, 80, "https://example.com", 1),
]
cur.executemany(
    "INSERT INTO events (name, description, category, start_date, end_date, "
    "ticket_price, total_seats, website, venue_id) "
    "VALUES (?,?,?,?,?,?,?,?,?)", events)

conn.commit()
conn.close()
print("Sample data added!")