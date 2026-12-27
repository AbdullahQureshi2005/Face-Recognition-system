"""Face-recognition attendance capture and marking."""
import cv2
import face_recognition
from camera import open_camera
from recognition import load_known_faces, find_match
from records import mark_attendance


def take_attendance(cursor):
    known_encodings, people = load_known_faces(cursor)
    if not people:
        print("No one is registered yet.")
        return
    camera = open_camera()
    if camera is None:
        return
    print("Attendance started. Press Q in the camera window to stop.")

    while True:
        ok, frame = camera.read()
        if not ok:
            print("Could not read from the camera.")
            break

        # Work on a half-size copy so recognition runs faster.
        small = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        locations = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, locations)

        for location, encoding in zip(locations, encodings):
            person = find_match(encoding, known_encodings, people)
            if person:
                user_id, name, roll_no = person
                if mark_attendance(cursor, user_id):
                    print(f"Attendance marked: {name} ({roll_no})")
                label, color = f"{name} - Present", (0, 255, 0)
            else:
                label, color = "Unknown", (0, 0, 255)

            top, right, bottom, left = [value * 2 for value in location]
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, label, (left, max(top - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        cv2.imshow("Attendance - Q: stop", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()
