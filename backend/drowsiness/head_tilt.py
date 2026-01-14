import math

# Mediapipe landmark indices
NOSE_TIP = 1
LEFT_EAR = 234
RIGHT_EAR = 454

def compute_angle(p1, p2):
    """ Returns angle between 2 points in degrees """
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    angle = math.degrees(math.atan2(dy, dx))
    return angle

def compute_head_tilt(landmarks, frame_w, frame_h):
    """
    Returns roll (left-right tilt) and pitch (forward nodding)
    """

    def pt(idx):
        lm = landmarks[idx]
        return (lm.x * frame_w, lm.y * frame_h)

    nose = pt(NOSE_TIP)
    left = pt(LEFT_EAR)
    right = pt(RIGHT_EAR)

    # Roll angle (tilt left-right)
    roll_angle = compute_angle(left, right)  # angle of ear-to-ear line

    # Pitch angle using nose height vs ear positions
    mid_ear_y = (left[1] + right[1]) / 2
    pitch_angle = mid_ear_y - nose[1]   # positive = head dropped forward

    return roll_angle, pitch_angle
