# Face Recognition Attendance System

A Python attendance application using OpenCV, `face_recognition`, and Microsoft SQL Server.

## Project structure

```text
FaceRecognitionAttendance/
├── main.py             # Application menu and entry point
├── config.py           # SQL Server, camera, and matching settings
├── database.py         # Database connection and table creation
├── camera.py           # Camera access and face capture
├── recognition.py      # Face encoding and matching
├── registration.py     # Person registration
├── attendance.py       # Live attendance capture
├── records.py          # View and delete attendance/person records
├── requirements.txt
├── .gitignore
└── faces/              # Locally stored face images (not uploaded)
```

## Requirements

- Python 3.10 or a compatible Python version supported by the installed packages
- Microsoft SQL Server (for example, SQL Server Express)
- A working webcam
- The SQL Server instance name configured in `config.py`

## Setup

1. Install and start Microsoft SQL Server.
2. Open `config.py` and update `DB_SERVER` to your SQL Server instance.
3. For Windows Authentication, leave `DB_USER` and `DB_PASSWORD` empty.
   For SQL Server Authentication, enter the username and password locally.
4. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows Command Prompt:

   ```bat
   venv\\Scripts\\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   python main.py
   ```

The application creates the `face_attendance` database and its tables if they do not already exist.

## Important privacy and GitHub note

Face images are biometric personal data. Keep real images in `faces/` on your own computer. The `.gitignore` file excludes the contents of that folder from Git. Do not commit database passwords, attendance exports, database backups, or real face images.
