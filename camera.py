"""Camera access and face-capture utilities."""
import cv2
import face_recognition
from config import CAMERA_INDEX


def open_camera():
    camera = cv2.VideoCapture(CAMERA_INDEX)
    if not camera.isOpened():
        print("Could not open the camera. Check CAMERA_INDEX and camera permissions.")
        return None
    return camera


def capture_face():
    """Show the camera and return (image, encoding) when SPACE is pressed."""
    camera = open_camera()
    if camera is None:
        return None
    print("Look at the camera. Press SPACE to capture or Q to cancel.")
    result = None
    while result is None:
        ok, frame = camera.read()
        if not ok:
            print("Could not read from the camera.")
            break
        cv2.imshow("Register - SPACE: capture, Q: cancel", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord(" "):
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            encodings = face_recognition.face_encodings(rgb)
            if len(encodings) == 1:
                result = (frame, encodings[0])
            else:
                print(f"Found {len(encodings)} faces. Exactly one is needed, try again.")
    camera.release()
    cv2.destroyAllWindows()
    return result
