
class NotAllowed(Exception):
    pass


class PermissionDenied(Exception):
    pass


TRANSITIONS = {
    ("Submitted", "assign"): "Assigned",
    ("Submitted", "cancel"): "Cancelled",
    ("Assigned", "start repair"): "InProgress",
    ("Assigned", "cancel"): "Cancelled",
    ("InProgress", "complete repair"): "Completed",
    ("Completed", "complete repair"): "Completed",
}


def next_state(state, event):
    if (state, event) not in TRANSITIONS:
        raise NotAllowed(
            f"Event '{event}' is not allowed when request is {state}"
        )

    return TRANSITIONS[(state, event)]


def assign_repair_request(db, request_id, technician_id):
    technician = db.execute(
        "SELECT id, is_available FROM technicians WHERE id = ?",
        (technician_id,)
    ).fetchone()

    if technician is None:
        raise ValueError("Technician not found")

    if technician["is_available"] != 1:
        raise ValueError("Technician is not available")

    request = db.execute(
        "SELECT id, status FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()

    if request is None:
        raise ValueError("Repair request not found")

    new_status = next_state(request["status"], "assign")

    db.execute(
        """
        UPDATE repair_requests
        SET technician_id = ?, status = ?
        WHERE id = ?
        """,
        (technician_id, new_status, request_id)
    )

    db.commit()

    return db.execute(
        "SELECT * FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()


def cancel_repair_request(db, request_id, resident_id):
    request = db.execute(
        "SELECT id, resident_id, status FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()

    if request is None:
        raise ValueError("Repair request not found")

    if request["resident_id"] != resident_id:
        raise PermissionDenied(
            "Resident cannot cancel another resident's request"
        )

    new_status = next_state(request["status"], "cancel")

    db.execute(
        "UPDATE repair_requests SET status = ? WHERE id = ?",
        (new_status, request_id)
    )

    db.commit()

    return db.execute(
        "SELECT * FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()


def start_repair_request(db, request_id, technician_id):
    request = db.execute(
        "SELECT id, technician_id, status FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()

    if request is None:
        raise ValueError("Repair request not found")

    if request["technician_id"] != technician_id:
        raise PermissionDenied(
            "Only the assigned technician can start the repair"
        )

    new_status = next_state(request["status"], "start repair")

    db.execute(
        "UPDATE repair_requests SET status = ? WHERE id = ?",
        (new_status, request_id)
    )

    db.commit()

    return db.execute(
        "SELECT * FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()


def complete_repair_request(db, request_id, technician_id):
    request = db.execute(
        "SELECT id, technician_id, status FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()

    if request is None:
        raise ValueError("Repair request not found")

    if request["technician_id"] != technician_id:
        raise PermissionDenied(
            "Only the assigned technician can complete the repair"
        )

    new_status = next_state(request["status"], "complete repair")

    db.execute(
        "UPDATE repair_requests SET status = ? WHERE id = ?",
        (new_status, request_id)
    )

    db.commit()

    return db.execute(
        "SELECT * FROM repair_requests WHERE id = ?",
        (request_id,)
    ).fetchone()


def create_repair_request(
    db,
    resident_id,
    repair_category_id,
    dormitory_location_id,
    description
):
    if not description or not description.strip():
        raise ValueError("Description is required")

    resident = db.execute(
        "SELECT id FROM residents WHERE id = ?",
        (resident_id,)
    ).fetchone()

    if resident is None:
        raise ValueError("Resident not found")

    category = db.execute(
        "SELECT id FROM repair_categories WHERE id = ?",
        (repair_category_id,)
    ).fetchone()

    if category is None:
        raise ValueError("Repair category not found")

    location = db.execute(
        """
        SELECT id, type, resident_id
        FROM dormitory_locations
        WHERE id = ?
        """,
        (dormitory_location_id,)
    ).fetchone()

    if location is None:
        raise ValueError("Dormitory location not found")

    if (
        location["type"] == "Room"
        and location["resident_id"] != resident_id
    ):
        raise PermissionDenied(
            "Resident is not allowed to create a request for this room"
        )

    if location["type"] not in ("Room", "Shared"):
        raise ValueError("Invalid dormitory location type")

    cursor = db.execute(
        """
        INSERT INTO repair_requests (
            resident_id,
            technician_id,
            repair_category_id,
            dormitory_location_id,
            description,
            status
        )
        VALUES (?, NULL, ?, ?, ?, 'Submitted')
        """,
        (
            resident_id,
            repair_category_id,
            dormitory_location_id,
            description.strip()
        )
    )

    db.commit()

    return db.execute(
        "SELECT * FROM repair_requests WHERE id = ?",
        (cursor.lastrowid,)
    ).fetchone()
