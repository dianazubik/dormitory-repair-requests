
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "dormitory_repairs.db"


def get_connection():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def init_db():
    db = get_connection()

    try:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS residents (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                phone TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS technicians (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                specialty TEXT NOT NULL,
                phone TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS repair_categories (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                description TEXT
            );

            CREATE TABLE IF NOT EXISTS dormitory_locations (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                type TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS repair_requests (
                id INTEGER PRIMARY KEY,
                resident_id INTEGER NOT NULL REFERENCES residents(id),
                technician_id INTEGER REFERENCES technicians(id),
                repair_category_id INTEGER NOT NULL REFERENCES repair_categories(id),
                dormitory_location_id INTEGER NOT NULL REFERENCES dormitory_locations(id),
                description TEXT NOT NULL,
                status TEXT NOT NULL CHECK (
                    status IN (
                        'Submitted',
                        'Assigned',
                        'InProgress',
                        'Completed',
                        'Cancelled'
                    )
                )
            );
        """)
        
        # Add is_available to existing technicians table if it is missing
        technician_columns = db.execute(
            "PRAGMA table_info(technicians)"
        ).fetchall()

        technician_column_names = [
            column["name"] for column in technician_columns
        ]

        if "is_available" not in technician_column_names:
            db.execute("""
                ALTER TABLE technicians
                ADD COLUMN is_available INTEGER NOT NULL DEFAULT 1
                CHECK (is_available IN (0, 1))
            """)

        # Add resident_id to an existing database if it is missing
        columns = db.execute(
            "PRAGMA table_info(dormitory_locations)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        if "resident_id" not in column_names:
            db.execute("""
                ALTER TABLE dormitory_locations
                ADD COLUMN resident_id INTEGER REFERENCES residents(id)
            """)

        db.executemany(
            "INSERT OR IGNORE INTO residents (id, name, phone) VALUES (?, ?, ?)",
            [
                (1, "Test Resident", "+380000000001")
            ]
        )

        db.executemany(
            "INSERT OR IGNORE INTO technicians (id, name, specialty, phone) VALUES (?, ?, ?, ?)",
            [
                (1, "Test Technician", "Plumbing", "+380000000002")
            ]
        )

        db.executemany(
            "INSERT OR IGNORE INTO repair_categories (id, name, description) VALUES (?, ?, ?)",
            [
                (1, "Plumbing", "Water pipes and taps"),
                (2, "Electrical", "Electrical repairs")
            ]
        )

        db.executemany(
            "INSERT OR IGNORE INTO dormitory_locations (id, name, type) VALUES (?, ?, ?)",
            [
                (1, "Room 101", "Room"),
                (2, "Shared kitchen", "Shared")
            ]
        )

        # Assign Room 101 to the test resident
        db.execute("""
            UPDATE dormitory_locations
            SET resident_id = 1
            WHERE id = 1 AND type = 'Room' AND resident_id IS NULL
        """)

        db.commit()

    finally:
        db.close()
