from database import get_db_connection
from flask import Blueprint, jsonify, request
import jwt
import datetime
import bcrypt

event_bp = Blueprint("api", __name__)

JWT_SECRET = "change_this_secret"

User = {}  # email -> {name, password_hash}

DUMMY_EVENTS = [
    {
        "EventID": "E01",
        "AnimalType": "Cow",
        "Distance": "15m",
        "ProximityLevel": "Near",
        "PredictedBehaviour": "Likely to cross",
        "Location": "Zone A",
        "Timestamp": "2025-02-07 10:30",
        "Snapshot": "cow.jpeg"
    },
    {
        "EventID": "E02",
        "AnimalType": "Dog",
        "Distance": "Out of range",
        "ProximityLevel": "Far",
        "PredictedBehaviour": "Moving away",
        "Location": "Zone B",
        "Timestamp": "2025-02-07 11:15",
        "Snapshot": "dog.jpeg"
    },
    {
        "EventID": "E03",
        "AnimalType": "Elephant",
        "Distance": "8m",
        "ProximityLevel": "Very Near",
        "PredictedBehaviour": "High risk crossing",
        "Location": "Zone C",
        "Timestamp": "2025-02-07 12:05",
        "Snapshot": "elephant.jpeg"
    }
]

def require_auth(req):
    header = req.headers.get("Authorization", "")
    token = header.replace("Bearer ", "").strip()
    if not token:
        return None, ("No token", 401)
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return payload, None
    except Exception:
        return None, ("Invalid token", 401)

@event_bp.route("/api/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not name or not email or not password:
        return jsonify({"success": False, "message": "Missing fields"}), 400

    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "DB connection failed"}), 500

    try:
        cur = conn.cursor()

        cur.execute("SELECT UserID FROM User WHERE Email=%s", (email,))
        if cur.fetchone():
            cur.close()
            conn.close()
            return jsonify({"success": False, "message": "Email already registered"}), 409

        cur.execute("SELECT UserID FROM User ORDER BY UserID DESC LIMIT 1")
        last = cur.fetchone()
        if not last:
            user_id = "U001"
        else:
            n = int(last[0][1:]) + 1
            user_id = f"U{n:03d}"

        pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

        cur.execute(
            "INSERT INTO User (UserID, Name, Email, Password) VALUES (%s,%s,%s,%s)",
            (user_id, name, email, pw_hash)
        )
        conn.commit()

        cur.close()
        conn.close()
        return jsonify({"success": True, "message": "Registered successfully"})

    except Exception as e:
        conn.close()
        return jsonify({"success": False, "message": str(e)}), 500
@event_bp.route("/api/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "DB connection failed"}), 500

    try:
        cur = conn.cursor()
        cur.execute("SELECT UserID, Password FROM User WHERE Email=%s", (email,))
        row = cur.fetchone()
        cur.close()
        conn.close()

        if not row:
            return jsonify({"success": False, "message": "Invalid email or password"}), 401

        user_id, pw_hash = row
        if not bcrypt.checkpw(password.encode("utf-8"), pw_hash.encode("utf-8")):
            return jsonify({"success": False, "message": "Invalid email or password"}), 401

        token = jwt.encode(
            {"userId": user_id, "email": email, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=6)},
            JWT_SECRET,
            algorithm="HS256"
        )
        return jsonify({"success": True, "token": token})

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@event_bp.route("/api/dashboard", methods=["GET"])
def dashboard():
    payload, err = require_auth(request)
    if err:
        msg, code = err
        return jsonify({"success": False, "message": msg}), code

    return jsonify({"success": True, "todayEvents": len(DUMMY_EVENTS)})

@event_bp.route("/api/events", methods=["POST"])
def create_event():
    payload, err = require_auth(request)
    if err:
        msg, code = err
        return jsonify({"success": False, "message": msg}), code

    data = request.get_json() or {}

    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "DB connection failed"}), 500

    try:
        cur = conn.cursor()

        # If EventID not sent, generate E001, E002...
        event_id = data.get("EventID")
        if not event_id:
            cur.execute("SELECT EventID FROM DetectionEvent ORDER BY EventID DESC LIMIT 1")
            last = cur.fetchone()
            if not last:
                event_id = "E001"
            else:
                n = int(last[0][1:]) + 1
                event_id = f"E{n:03d}"

        # If Timestamp not sent, use NOW()
        timestamp = data.get("Timestamp")

        # If not provided, generate current timestamp
        if not timestamp:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cur.execute("""
            INSERT INTO DetectionEvent
            (EventID, Timestamp, AnimalType, Distance, ProximityLevel, PredictedBehaviour, Location, Snapshot, UserID)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            event_id,
            timestamp,                     # must be "YYYY-MM-DD HH:MM:SS" or None
            data.get("AnimalType"),
            data.get("Distance"),
            data.get("ProximityLevel"),
            data.get("PredictedBehaviour"),
            data.get("Location"),
            data.get("Snapshot"),
            None                           # UserID optional for now
        ))

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"success": True, "message": "Event saved", "EventID": event_id})

    except Exception as e:
        conn.close()
        return jsonify({"success": False, "message": str(e)}), 500
@event_bp.route("/api/events", methods=["GET"])
def get_events():
    payload, err = require_auth(request)
    if err:
        msg, code = err
        return jsonify({"success": False, "message": msg}), code

    # Try DB first
    conn = get_db_connection()
    if conn:
        try:
            cur = conn.cursor(dictionary=True)
            cur.execute("""
                SELECT
                  EventID,
                  DATE_FORMAT(Timestamp, '%Y-%m-%d %H:%i:%s') AS Timestamp,
                  AnimalType, Distance, ProximityLevel,
                  PredictedBehaviour, Location, Snapshot
                FROM DetectionEvent
                ORDER BY Timestamp DESC
            """)
            rows = cur.fetchall()
            cur.close()
            conn.close()

            # If DB has rows, return them
            if rows and len(rows) > 0:
                return jsonify({"success": True, "events": rows})

        except Exception:
            # If DB fails, fall back to dummy
            try:
                conn.close()
            except Exception:
                pass

    # Fallback: dummy data
    return jsonify({"success": True, "events": DUMMY_EVENTS})

@event_bp.route("/api/events/<event_id>", methods=["GET"])
def get_event_by_id(event_id):
    payload, err = require_auth(request)
    if err:
        msg, code = err
        return jsonify({"success": False, "message": msg}), code

    # Try DB first
    conn = get_db_connection()
    if conn:
        try:
            cur = conn.cursor(dictionary=True)
            cur.execute("""
                SELECT
                  EventID,
                  DATE_FORMAT(Timestamp, '%Y-%m-%d %H:%i:%s') AS Timestamp,
                  AnimalType, Distance, ProximityLevel,
                  PredictedBehaviour, Location, Snapshot
                FROM DetectionEvent
                WHERE EventID=%s
            """, (event_id,))
            row = cur.fetchone()
            cur.close()
            conn.close()

            if row:
                return jsonify({"success": True, "event": row})

        except Exception:
            try:
                conn.close()
            except Exception:
                pass

    # Fallback: dummy
    for e in DUMMY_EVENTS:
        if e["EventID"] == event_id:
            return jsonify({"success": True, "event": e})

    return jsonify({"success": False, "message": "Event not found"}), 404
@event_bp.route("/api/seed", methods=["POST"])
def seed_dummy_events():
    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "DB connection failed"}), 500

    try:
        cur = conn.cursor()

        for e in DUMMY_EVENTS:
            cur.execute("""
                INSERT IGNORE INTO DetectionEvent
                (EventID, Timestamp, AnimalType, Distance, ProximityLevel, PredictedBehaviour, Location, Snapshot, UserID)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                e["EventID"],
                e["Timestamp"],
                e["AnimalType"],
                e["Distance"],
                e["ProximityLevel"],
                e["PredictedBehaviour"],
                e["Location"],
                e["Snapshot"],
                None
            ))

        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"success": True, "message": "Dummy events inserted"})

    except Exception as ex:
        conn.close()
        return jsonify({"success": False, "message": str(ex)}), 500