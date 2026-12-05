ALTER TABLE venues ADD COLUMN state TEXT;
UPDATE venues SET state = 'Maharashtra' WHERE city IN ('Nagpur', 'Pune');

ALTER TABLE events ADD COLUMN booking_enabled INTEGER DEFAULT 0;
UPDATE events SET booking_enabled = 1;