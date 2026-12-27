"""Application settings for the Face Recognition Attendance System."""
from pathlib import Path

# SQL Server settings. Update DB_SERVER for your SQL Server instance.
DB_SERVER = r"localhost\SQLEXPRESS"
DB_USER = ""
DB_PASSWORD = ""
DB_NAME = "face_attendance"

# Camera and face-matching settings.
CAMERA_INDEX = 0
TOLERANCE = 0.5

# Registered face images are stored as <user_id>.jpg in this folder.
BASE_DIR = Path(__file__).resolve().parent
FACES_DIR = BASE_DIR / "faces"
