import math

# Mediapipe 478-landmark eye indices
LEFT_EYE_IDX = [33, 160, 158, 133, 153, 144]
RIGHT_EYE_IDX = [362, 385, 387, 263, 373, 380]


def _euclidean(p1, p2):
    return math.dist(p1, p2)


def _eye_ear(landmarks, indices, frame_w, frame_h):
    """
    landmarks: result.face_landmarks[0]  (list of 478 landmarks)
    indices: list of 6 ints for one eye
    frame_w, frame_h: image size
    """
    pts = []
    for i in indices:
        lm = landmarks[i]
        pts.append((lm.x * frame_w, lm.y * frame_h))

    p1, p2, p3, p4, p5, p6 = pts

    # EAR formula
    A = _euclidean(p2, p6)
    B = _euclidean(p3, p5)
    C = _euclidean(p1, p4)

    if C == 0:
        return 0.0

    ear = (A + B) / (2.0 * C)
    return ear


def compute_ear(landmarks, frame_w, frame_h):
    """
    Returns (left_EAR, right_EAR, avg_EAR)
    """
    left_ear = _eye_ear(landmarks, LEFT_EYE_IDX, frame_w, frame_h)
    right_ear = _eye_ear(landmarks, RIGHT_EYE_IDX, frame_w, frame_h)
    avg = (left_ear + right_ear) / 2.0
    return left_ear, right_ear, avg
