"""Load registered face encodings and match faces."""
from config import FACES_DIR, TOLERANCE
import face_recognition
import numpy as np


def load_known_faces(cursor):
    """Return (id, name, roll_no) for every registered person."""
    encodings, people = [], []
    cursor.execute("SELECT id, name, roll_no FROM users")
    for user_id, name, roll_no in cursor.fetchall():
        path = FACES_DIR / f"{user_id}.jpg"
        found = []
        if path.exists():
            found = face_recognition.face_encodings(face_recognition.load_image_file(path))
        if found:
            encodings.append(found[0])
            people.append((user_id, name, roll_no))
        else:
            print(f"Warning: no usable face image for {name} ({roll_no}).")
    return encodings, people


def find_match(encoding, known_encodings, people):
    """Return the closest registered person, or None if the face is unknown."""
    if not known_encodings:
        return None
    distances = face_recognition.face_distance(known_encodings, encoding)
    best = np.argmin(distances)
    return people[best] if distances[best] <= TOLERANCE else None
