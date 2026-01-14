import cv2
from backend.drowsiness.facemesh import FaceMeshDetector

detector = FaceMeshDetector()

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    landmarks = detector.get_landmarks(frame)

    for x, y in landmarks:
        cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)

    cv2.imshow("Face Mesh Test", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
