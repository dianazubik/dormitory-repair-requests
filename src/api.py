
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from src.db import init_db, get_connection
from src.requests import create_repair_request, PermissionDenied


class RepairRequestHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        if self.path != "/repair-requests":
            self.send_error(404, "Endpoint not found")
            return

        try:
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length)
            data = json.loads(body)

            resident_id = data.get("resident_id")
            repair_category_id = data.get("repair_category_id")
            dormitory_location_id = data.get("dormitory_location_id")
            description = data.get("description")

            if not all([
                resident_id,
                repair_category_id,
                dormitory_location_id,
                description
            ]):
                raise ValueError("All fields are required")

            db = get_connection()

            try:
                request = create_repair_request(
                    db,
                    resident_id,
                    repair_category_id,
                    dormitory_location_id,
                    description
                )
            finally:
                db.close()

            print(
                "Messenger Bot notification: New repair request",
                request["id"]
            )

            response = {
                "id": request["id"],
                "resident_id": request["resident_id"],
                "repair_category_id": request["repair_category_id"],
                "dormitory_location_id": request["dormitory_location_id"],
                "description": request["description"],
                "status": request["status"]
            }

            self.send_response(201)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode("utf-8"))

        except PermissionDenied as error:
            self.send_json_error(403, str(error))

        except (ValueError, json.JSONDecodeError) as error:
            self.send_json_error(400, str(error))

        except Exception as error:
            print("Internal server error:", error)
            self.send_json_error(500, "Internal server error")

    def send_json_error(self, status, message):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        response = {"error": message}
        self.wfile.write(json.dumps(response).encode("utf-8"))


if __name__ == "__main__":
    init_db()

    server = HTTPServer(("localhost", 8000), RepairRequestHandler)

    print("Server started at http://localhost:8000")
    server.serve_forever()
