import cv2
import numpy as np
import time
from pathlib import Path


eye_cascade_path = Path(__file__).parent / "haarcascade_eye.xml"
face_cascade_path = Path(__file__).parent / "haarcascade_frontalface_default.xml"
mouth_cascade_path = Path(__file__).parent / "haarcascade_mcs_mouth.xml"

eye_cascade = cv2.CascadeClassifier(str(eye_cascade_path))
face_cascade = cv2.CascadeClassifier(str(face_cascade_path))
mouth_cascade = cv2.CascadeClassifier(str(mouth_cascade_path))


print("Mouth cascade path:", mouth_cascade_path)
print("Loaded:", not mouth_cascade.empty())

# Time tracking
last_open_time = time.time()
DROWSY_THRESHOLD = 2.0  # seconds eyes must stay closed


def detect_drowsiness(image_bytes):
    global last_open_time

    # Convert bytes → numpy image
    image_array = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    if frame is None:
        frame = cv2.imdecode(image_array, cv2.IMREAD_ANYCOLOR)

    if frame is None:
        return "error_decoding"

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Verify cascades
    if face_cascade.empty():
        return "face_cascade_not_loaded"
    if eye_cascade.empty():
        return "eye_cascade_not_loaded"
    if mouth_cascade.empty():
        return "mouth_cascade_invalid"   # Should never happen now

    # 1. FACE DETECTION
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

    if len(faces) == 0:
        return "no_face"

    # Process each detected face
    for (x, y, w, h) in faces:
        roi_gray = gray[y:y + h, x:x + w]

        # 2. EYE DETECTION
        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=4)

        if len(eyes) > 0:
            last_open_time = time.time()
            eye_status = "awake"
        else:
            eye_status = "closed"

        # 3. MOUTH (YAWN) DETECTION – search only in bottom 40% of the face
        h_half = int(h * 0.6)
        lower_face = roi_gray[h_half:h, :]

        mouths = mouth_cascade.detectMultiScale(
            lower_face,
            scaleFactor=1.3,
            minNeighbors=15
        )

        yawn_detected = False

        for (mx, my, mw, mh) in mouths:
            # adjust y coordinate offset
            my += h_half

            # simple mouth-open ratio check
            if mh > mw * 0.4:  # mouth is tall relative to width → yawn
                yawn_detected = True
                break

        if yawn_detected:
            return "yawn"

        # 4. EYE-CLOSURE DROWSINESS LOGIC
        if eye_status == "closed":
            elapsed = time.time() - last_open_time
            if elapsed > DROWSY_THRESHOLD:
                return "drowsy"
            else:
                return "maybe"

        return "awake"

    return "maybe"
