ALTER TABLE venues ADD COLUMN latitude REAL;
ALTER TABLE venues ADD COLUMN longitude REAL;

CREATE TABLE IF NOT EXISTS venue_images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    venue_id INTEGER NOT NULL,
    image_url TEXT NOT NULL,
    credit TEXT,
    FOREIGN KEY (venue_id) REFERENCES venues(id)
);

CREATE TABLE IF NOT EXISTS event_images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL,
    image_url TEXT NOT NULL,
    credit TEXT,
    FOREIGN KEY (event_id) REFERENCES events(id)
);

ALTER TABLE events ADD COLUMN status TEXT DEFAULT 'approved';
ALTER TABLE events ADD COLUMN last_checked TEXT;
ALTER TABLE events ADD COLUMN created_by INTEGER;

ALTER TABLE users ADD COLUMN is_admin INTEGER DEFAULT 0;