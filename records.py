"""Attendance record viewing and deletion operations."""
from config import FACES_DIR


def mark_attendance(cursor, user_id):
    """Record attendance. Return True only if this is the first time today."""
    cursor.execute("""
        INSERT INTO attendance (user_id, attendance_date, attendance_time)
        SELECT ?, CAST(GETDATE() AS DATE), CAST(GETDATE() AS TIME(0))
        WHERE NOT EXISTS (
            SELECT 1 FROM attendance
            WHERE user_id = ? AND attendance_date = CAST(GETDATE() AS DATE)
        )""", (user_id, user_id))
    return cursor.rowcount == 1


def view_attendance(cursor):
    cursor.execute("""
        SELECT u.roll_no, u.name, a.attendance_date, a.attendance_time
        FROM attendance a JOIN users u ON u.id = a.user_id
        ORDER BY a.attendance_date DESC, a.attendance_time DESC""")
    rows = cursor.fetchall()
    if not rows:
        print("No attendance records yet.")
        return
    print(f"\n{'Roll No':<18}{'Name':<25}{'Date':<13}Time")
    for roll_no, name, date, time in rows:
        print(f"{roll_no:<18}{name:<25}{str(date):<13}{time}")


def delete_attendance(cursor):
    """Delete one attendance record using its record ID."""
    cursor.execute("""
        SELECT a.id, u.roll_no, u.name, a.attendance_date, a.attendance_time
        FROM attendance a JOIN users u ON u.id = a.user_id
        ORDER BY a.attendance_date DESC, a.attendance_time DESC""")
    rows = cursor.fetchall()
    if not rows:
        print("No attendance records to delete.")
        return

    print(f"\n{'ID':<8}{'Roll No':<18}{'Name':<25}{'Date':<13}Time")
    for record_id, roll_no, name, date, time in rows:
        print(f"{record_id:<8}{roll_no:<18}{name:<25}{str(date):<13}{time}")

    record_id = input("\nEnter the attendance record ID to delete (or press Enter to cancel): ").strip()
    if not record_id:
        print("Deletion cancelled.")
        return
    if not record_id.isdigit():
        print("Please enter a valid numeric record ID.")
        return

    cursor.execute("SELECT id FROM attendance WHERE id = ?", (int(record_id),))
    if not cursor.fetchone():
        print("Attendance record not found.")
        return

    confirm = input("Are you sure you want to delete this attendance record? (y/n): ").strip().lower()
    if confirm != "y":
        print("Deletion cancelled.")
        return

    cursor.execute("DELETE FROM attendance WHERE id = ?", (int(record_id),))
    print("Attendance record deleted successfully.")


def delete_person(cursor):
    """Delete a registered person, their attendance records, and their face image."""
    cursor.execute("SELECT id, name, roll_no FROM users ORDER BY roll_no")
    rows = cursor.fetchall()
    if not rows:
        print("No registered people to delete.")
        return

    print(f"\n{'Roll No':<18}{'Name':<25}")
    for user_id, name, roll_no in rows:
        print(f"{roll_no:<18}{name:<25}")

    roll_no = input("\nEnter the roll number of the person to delete (or press Enter to cancel): ").strip()
    if not roll_no:
        print("Deletion cancelled.")
        return

    cursor.execute("SELECT id, name FROM users WHERE roll_no = ?", (roll_no,))
    person = cursor.fetchone()
    if not person:
        print("No registered person found with that roll number.")
        return

    user_id, name = person
    confirm = input(
        f"Delete {name} ({roll_no}) and all of their attendance records? (y/n): "
    ).strip().lower()
    if confirm != "y":
        print("Deletion cancelled.")
        return

    # Remove dependent attendance rows before deleting the registered person.
    cursor.execute("DELETE FROM attendance WHERE user_id = ?", (user_id,))
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))

    face_path = FACES_DIR / f"{user_id}.jpg"
    if face_path.exists():
        face_path.unlink()

    print(f"{name} and their attendance records were deleted successfully.")
