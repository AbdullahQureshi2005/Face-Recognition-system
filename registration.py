"""Register a person and save their face image."""
import cv2
from config import FACES_DIR
from camera import capture_face
from recognition import find_match, load_known_faces


def register(cursor):
    name = input("Name: ").strip()
    roll_no = input("Roll number: ").strip()
    if not name or not roll_no:
        print("Name and roll number are required.")
        return
    cursor.execute("SELECT id FROM users WHERE roll_no = ?", (roll_no,))
    if cursor.fetchone():
        print("This roll number is already registered.")
        return

    captured = capture_face()
    if captured is None:
        print("Registration cancelled.")
        return
    frame, encoding = captured

    match = find_match(encoding, *load_known_faces(cursor))
    if match:
        print(f"This face is already registered as {match[1]} ({match[2]}).")
        return

    cursor.execute(
        "INSERT INTO users (name, roll_no) OUTPUT INSERTED.id VALUES (?, ?)",
        (name, roll_no),
    )
    user_id = cursor.fetchone()[0]
    FACES_DIR.mkdir(exist_ok=True)
    if cv2.imwrite(str(FACES_DIR / f"{user_id}.jpg"), frame):
        print("============================")
        print(f"{name} registered successfully.")
        print("=============================")
    else:
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        print("Could not save the face image. Registration cancelled.")
