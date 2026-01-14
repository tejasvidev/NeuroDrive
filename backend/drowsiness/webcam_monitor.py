import cv2
from backend.drowsiness.eye_tracker import detect_drowsiness

def start_webcam_monitor():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Could not access webcam")
        return

    print("🎥 Webcam monitoring started... Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame")
            break

        # Encode frame → bytes for our detection function
        _, buffer = cv2.imencode('.jpg', frame)
        image_bytes = buffer.tobytes()

        # Run our detection
        status = detect_drowsiness(image_bytes)

        # Show status on screen
        label = f"Status: {status}"
        color = (0,255,0) if status=="awake" else (0,165,255) if status=="yawn" else (0,0,255)

        cv2.putText(frame, label, (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        # Display
        cv2.imshow("NeuroDrive - Real Time Monitor", frame)

        # Press q to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
if __name__ == "__main__":
    start_webcam_monitor()
