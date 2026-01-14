import cv2
from backend.drowsiness.facemesh import FaceMeshDetector

print("Initializing FaceMesh...")
detector = FaceMeshDetector()
print("FaceMesh loaded successfully.")

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ ERROR: Camera not detected.")
    exit()

print("Camera opened successfully.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ ERROR: Couldn't read frame.")
        break

    print("Frame captured.")

    try:
        landmarks = detector.get_landmarks(frame)
        print("Landmarks detected:", len(landmarks))
    except Exception as e:
        print("Landmark error:", e)
        continue

    # Draw the landmarks
    for (x, y) in landmarks:
        cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)

    # Force create window (fix for PyCharm GUI issue)
    cv2.namedWindow("Face Mesh Test", cv2.WINDOW_NORMAL)
    cv2.imshow("Face Mesh Test", frame)
    cv2.resizeWindow("Face Mesh Test", 800, 600)

    print("Sample landmarks:", landmarks[:5])

    # ESC key to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
