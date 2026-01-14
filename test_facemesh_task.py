import cv2
import time
import os
import mediapipe as mp
from backend.drowsiness.ear import compute_ear
from backend.drowsiness.mar import compute_mar
from backend.drowsiness.head_tilt import compute_head_tilt
from backend.drowsiness.safety_score import compute_safety_score
from backend.drowsiness.alarm import start_alarm, stop_alarm
from backend.drowsiness.logger import log_event
from backend.main import driver_state   # ⭐ NEW

# Mediapipe Tasks imports
VisionRunningMode = mp.tasks.vision.RunningMode
BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions

# ----- CONFIG -----
MODEL_PATH = "backend/drowsiness/models/face_landmarker.task"

# EAR detection
EAR_THRESHOLD = 0.21
CONSEC_FRAMES_DROWSY = 15

# MAR detection
MAR_THRESHOLD = 0.65
CONSEC_FRAMES_YAWN = 10

# Head tilt detection
ROLL_THRESHOLD = 18
PITCH_THRESHOLD = 25

# Safety score thresholds
SAFE_SCORE = 70
DANGER_SCORE = 50

FRAME_SAVE_PATH = "backend/static/latest_frame.jpg"
os.makedirs("backend/static", exist_ok=True)
# -------------------

options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=VisionRunningMode.IMAGE,
    output_face_blendshapes=False,
    output_facial_transformation_matrixes=False
)
detector = FaceLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)

closed_counter = 0
yawn_counter = 0
eye_closed_frames = 0
yawn_frames = 0

alarm_on = False
alarm_start_time = 0

logging_active = False


while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ------------ KEYBOARD CONTROLS ------------
    key = cv2.waitKey(1) & 0xFF

    if key == ord('l'):
        logging_active = True
        log_event("LOGGING STARTED")

    if key == ord('s'):
        logging_active = False
        log_event("LOGGING STOPPED")

    if key == 27:
        break
    # -------------------------------------------

    # Logging indicator
    if logging_active:
        cv2.putText(frame, "LOGGING: ON", (400, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 220, 0), 2)
    else:
        cv2.putText(frame, "LOGGING: OFF", (400, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 220), 2)

    h, w = frame.shape[:2]
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
    result = detector.detect(mp_image)

    if result.face_landmarks:
        lm_list = result.face_landmarks[0]

        # Draw landmarks
        for lm in lm_list:
            x = int(lm.x * w)
            y = int(lm.y * h)
            cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)

        # ----- EAR -----
        left_ear, right_ear, avg_ear = compute_ear(lm_list, w, h)
        if avg_ear < EAR_THRESHOLD:
            closed_counter += 1
        else:
            closed_counter = 0
        drowsy = closed_counter >= CONSEC_FRAMES_DROWSY

        # ----- MAR -----
        mar = compute_mar(lm_list, w, h)
        if mar > MAR_THRESHOLD:
            yawn_counter += 1
        else:
            yawn_counter = 0
        yawning = yawn_counter >= CONSEC_FRAMES_YAWN

        # ----- HEAD TILT -----
        roll, pitch = compute_head_tilt(lm_list, w, h)
        tilt_left = roll > ROLL_THRESHOLD
        tilt_right = roll < -ROLL_THRESHOLD
        head_drop = pitch > PITCH_THRESHOLD

        # ----- COUNTERS -----
        eye_closed_frames = closed_counter
        yawn_frames = yawn_counter

        # ----- SAFETY SCORE -----
        score = compute_safety_score(
            avg_ear, mar,
            roll, pitch,
            drowsy, yawning, head_drop,
            eye_closed_frames, yawn_frames
        )

        # ----- UPDATE FASTAPI SHARED STATE -----
        driver_state["ear"] = float(avg_ear)
        driver_state["mar"] = float(mar)
        driver_state["roll"] = float(roll)
        driver_state["pitch"] = float(pitch)
        driver_state["drowsy"] = bool(drowsy)
        driver_state["yawning"] = bool(yawning)
        driver_state["head_drop"] = bool(head_drop)
        driver_state["tilt_left"] = bool(tilt_left)
        driver_state["tilt_right"] = bool(tilt_right)
        driver_state["safety_score"] = float(score)
        driver_state["alarm"] = "ON" if alarm_on else "OFF"

        # ----- DISPLAY TEXT -----
        cv2.putText(frame, f"EAR: {avg_ear:.3f}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

        cv2.putText(frame, f"MAR: {mar:.3f}", (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 200, 0), 2)

        cv2.putText(frame, f"Roll: {roll:.1f}", (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

        cv2.putText(frame, f"Pitch: {pitch:.1f}", (20, 160),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

        if drowsy:
            cv2.putText(frame, "DROWSY", (20, 210),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)

        if yawning:
            cv2.putText(frame, "YAWN DETECTED", (20, 250),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 140, 255), 3)

        if tilt_left:
            cv2.putText(frame, "HEAD TILT LEFT", (20, 290),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 100, 0), 3)

        if tilt_right:
            cv2.putText(frame, "HEAD TILT RIGHT", (20, 330),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 100, 0), 3)

        if head_drop:
            cv2.putText(frame, "HEAD DROPPING (MICROSLEEP)", (20, 370),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 3)

        # ----- LOGGING EVENTS -----
        if logging_active:
            if drowsy:
                log_event(f"DROWSY detected (EAR={avg_ear:.3f})")
            if yawning:
                log_event(f"YAWN detected (MAR={mar:.3f})")
            if tilt_left:
                log_event("HEAD TILT LEFT detected")
            if tilt_right:
                log_event("HEAD TILT RIGHT detected")
            if head_drop:
                log_event("HEAD DROPPING detected (MICROSLEEP)")
            if score < 50:
                log_event(f"Low Safety Score: {score:.1f}")

        # ----- SAFETY SCORE DISPLAY -----
        color = (0, 255, 0) if score > SAFE_SCORE else (0, 165, 255) if score > DANGER_SCORE else (0, 0, 255)
        cv2.putText(frame, f"SAFETY SCORE: {score:.1f}", (20, 420),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 3)

        # ===== ALARM CONTROL WITH 3-SECOND DELAY =====
        unsafe = (score < DANGER_SCORE) or drowsy or head_drop

        if unsafe and not alarm_on:
            start_alarm()
            alarm_on = True
            alarm_start_time = time.time()
            if logging_active:
                log_event("ALARM started")

        elif not unsafe and alarm_on:
            if time.time() - alarm_start_time >= 3:
                stop_alarm()
                alarm_on = False
                if logging_active:
                    log_event("ALARM stopped")

    else:
        if alarm_on:
            stop_alarm()
            alarm_on = False

    # ⭐ Save frame for dashboard video
    cv2.imwrite(FRAME_SAVE_PATH, frame)

    cv2.imshow("NeuroDrive: Drowsiness + Yawn + Tilt + Safety + Alarm + Logs", frame)

# Cleanup
if alarm_on:
    stop_alarm()

cap.release()
cv2.destroyAllWindows()
