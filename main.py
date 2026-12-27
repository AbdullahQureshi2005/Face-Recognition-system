"""Run the Face Recognition Attendance System."""
import mssql_python

from database import connect_database
from registration import register
from attendance import take_attendance
from records import view_attendance, delete_attendance, delete_person


def main():
    try:
        db, cursor = connect_database()
    except mssql_python.Error as error:
        print(f"Database error: {error}")
        print("Make sure SQL Server is running and the settings in config.py are correct.")
        return

    actions = {
        "1": register,
        "2": take_attendance,
        "3": view_attendance,
        "4": delete_attendance,
        "5": delete_person,
    }
    while True:
            print("\n========== ATTENDANCE SYSTEM ==========")
            print("1. Register person")
            print("2. Take attendance")
            print("3. View records")
            print("4. Delete attendance record")
            print("5. Delete registered person")
            print("6. Exit")
            print("======================================")
            choice = input("Choose: ").strip()
            if choice == "6":
                break
            if choice in actions:
                actions[choice](cursor)
            else:
                print("Invalid choice.")
    db.close()


if __name__ == "__main__":
    main()
