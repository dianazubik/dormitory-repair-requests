
import unittest
import sqlite3

from src.requests import (
    next_state,
    NotAllowed,
    PermissionDenied,
    TRANSITIONS,
    create_repair_request,
    assign_repair_request,
    cancel_repair_request,
    start_repair_request,
    complete_repair_request
)


class TestStateMachine(unittest.TestCase):

    def test_allowed_transitions(self):
        for (state, event), expected_state in TRANSITIONS.items():
            with self.subTest(state=state, event=event):
                self.assertEqual(
                    next_state(state, event),
                    expected_state
                )

    def test_forbidden_transitions(self):
        states = [
            "Submitted",
            "Assigned",
            "InProgress",
            "Completed",
            "Cancelled"
        ]

        events = [
            "assign",
            "start repair",
            "complete repair",
            "cancel"
        ]

        for state in states:
            for event in events:
                if (state, event) not in TRANSITIONS:
                    with self.subTest(state=state, event=event):
                        with self.assertRaises(NotAllowed):
                            next_state(state, event)


class TestRepairRequestPermissions(unittest.TestCase):

    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys = ON")

        self.db.executescript("""
            CREATE TABLE residents (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                phone TEXT NOT NULL
            );

            CREATE TABLE technicians (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                specialty TEXT NOT NULL,
                phone TEXT NOT NULL,
                is_available INTEGER NOT NULL DEFAULT 1
            );

            CREATE TABLE repair_categories (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                description TEXT
            );

            CREATE TABLE dormitory_locations (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                type TEXT NOT NULL,
                resident_id INTEGER REFERENCES residents(id)
            );

            CREATE TABLE repair_requests (
                id INTEGER PRIMARY KEY,
                resident_id INTEGER NOT NULL REFERENCES residents(id),
                technician_id INTEGER REFERENCES technicians(id),
                repair_category_id INTEGER NOT NULL REFERENCES repair_categories(id),
                dormitory_location_id INTEGER NOT NULL REFERENCES dormitory_locations(id),
                description TEXT NOT NULL,
                status TEXT NOT NULL
            );

            INSERT INTO residents VALUES
                (1, 'First Resident', '+380000000001'),
                (2, 'Second Resident', '+380000000002');

            INSERT INTO technicians (
                id, name, specialty, phone, is_available
            ) VALUES (
                1, 'Test Technician', 'Plumbing', '+380000000003', 1
            );

            INSERT INTO repair_categories VALUES
                (1, 'Plumbing', 'Water pipes and taps');

            INSERT INTO dormitory_locations VALUES
                (1, 'Room 101', 'Room', 1),
                (2, 'Shared kitchen', 'Shared', NULL),
                (3, 'Room 102', 'Room', 2);
        """)

    def tearDown(self):
        self.db.close()

    def create_test_request(self):
        return create_repair_request(
            self.db, 1, 1, 1, "Test repair request"
        )

    def create_assigned_request(self):
        request = self.create_test_request()

        return assign_repair_request(
            self.db, request["id"], 1
        )

    def test_resident_can_create_request_for_own_room(self):
        request = create_repair_request(
            self.db, 1, 1, 1, "Repair in own room"
        )

        self.assertEqual(request["status"], "Submitted")

    def test_resident_can_create_request_for_shared_area(self):
        request = create_repair_request(
            self.db, 1, 1, 2, "Repair in shared kitchen"
        )

        self.assertEqual(request["status"], "Submitted")

    def test_resident_cannot_create_request_for_another_room(self):
        with self.assertRaises(PermissionDenied):
            create_repair_request(
                self.db, 1, 1, 3, "Repair in another room"
            )

        count = self.db.execute(
            "SELECT COUNT(*) FROM repair_requests"
        ).fetchone()[0]

        self.assertEqual(count, 0)

    def test_request_with_unknown_resident_is_rejected(self):
        with self.assertRaises(ValueError):
            create_repair_request(
                self.db, 99, 1, 1, "Test request"
            )

    def test_request_with_unknown_category_is_rejected(self):
        with self.assertRaises(ValueError):
            create_repair_request(
                self.db, 1, 99, 1, "Test request"
            )

    def test_request_with_unknown_location_is_rejected(self):
        with self.assertRaises(ValueError):
            create_repair_request(
                self.db, 1, 1, 99, "Test request"
            )

    def test_request_with_empty_description_is_rejected(self):
        with self.assertRaises(ValueError):
            create_repair_request(
                self.db, 1, 1, 1, ""
            )

    def test_available_technician_can_be_assigned(self):
        request = self.create_test_request()

        assigned = assign_repair_request(
            self.db, request["id"], 1
        )

        self.assertEqual(assigned["status"], "Assigned")
        self.assertEqual(assigned["technician_id"], 1)

    def test_unavailable_technician_cannot_be_assigned(self):
        request = self.create_test_request()

        self.db.execute(
            "UPDATE technicians SET is_available = 0 WHERE id = 1"
        )
        self.db.commit()

        with self.assertRaisesRegex(
            ValueError, "Technician is not available"
        ):
            assign_repair_request(
                self.db, request["id"], 1
            )

        saved_request = self.db.execute(
            "SELECT status, technician_id FROM repair_requests WHERE id = ?",
            (request["id"],)
        ).fetchone()

        self.assertEqual(saved_request["status"], "Submitted")
        self.assertIsNone(saved_request["technician_id"])

    def test_unknown_technician_cannot_be_assigned(self):
        request = self.create_test_request()

        with self.assertRaisesRegex(ValueError, "Technician not found"):
            assign_repair_request(
                self.db, request["id"], 99
            )

    def test_unknown_request_cannot_be_assigned(self):
        with self.assertRaisesRegex(ValueError, "Repair request not found"):
            assign_repair_request(
                self.db, 99, 1
            )

    def test_resident_can_cancel_submitted_request(self):
        request = self.create_test_request()

        cancelled = cancel_repair_request(
            self.db, request["id"], 1
        )

        self.assertEqual(cancelled["status"], "Cancelled")

    def test_resident_can_cancel_assigned_request(self):
        request = self.create_assigned_request()

        cancelled = cancel_repair_request(
            self.db, request["id"], 1
        )

        self.assertEqual(cancelled["status"], "Cancelled")

    def test_resident_cannot_cancel_another_residents_request(self):
        request = self.create_test_request()

        with self.assertRaises(PermissionDenied):
            cancel_repair_request(
                self.db, request["id"], 2
            )

        saved_request = self.db.execute(
            "SELECT status FROM repair_requests WHERE id = ?",
            (request["id"],)
        ).fetchone()

        self.assertEqual(saved_request["status"], "Submitted")

    def test_assigned_technician_can_start_repair(self):
        request = self.create_assigned_request()

        started = start_repair_request(
            self.db, request["id"], 1
        )

        self.assertEqual(started["status"], "InProgress")

    def test_assigned_technician_can_complete_repair(self):
        request = self.create_assigned_request()

        start_repair_request(
            self.db, request["id"], 1
        )

        completed = complete_repair_request(
            self.db, request["id"], 1
        )

        self.assertEqual(completed["status"], "Completed")

    def test_resident_cannot_cancel_request_in_progress(self):
        request = self.create_assigned_request()

        start_repair_request(
            self.db, request["id"], 1
        )

        with self.assertRaises(NotAllowed):
            cancel_repair_request(
                self.db, request["id"], 1
            )

        saved_request = self.db.execute(
            "SELECT status FROM repair_requests WHERE id = ?",
            (request["id"],)
        ).fetchone()

        self.assertEqual(saved_request["status"], "InProgress")


if __name__ == "__main__":
    unittest.main()
