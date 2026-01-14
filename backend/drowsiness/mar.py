import math

# Important mouth landmarks in Mediapipe 478
# Using stable points from FaceMesh documentation
UPPER_INNER = 13
LOWER_INNER = 14
UPPER_OUTER = 0
LOWER_OUTER = 17
LEFT_CORNER  = 61
RIGHT_CORNER = 291

def dist(p1, p2):
    return math.dist(p1, p2)

def compute_mar(landmarks, frame_w, frame_h):
    # Convert normalized to pixel coordinates
    def pt(idx):
        lm = landmarks[idx]
        return (lm.x * frame_w, lm.y * frame_h)

    p_upper_inner = pt(UPPER_INNER)
    p_lower_inner = pt(LOWER_INNER)
    p_upper_outer = pt(UPPER_OUTER)
    p_lower_outer = pt(LOWER_OUTER)
    p_left_corner = pt(LEFT_CORNER)
    p_right_corner = pt(RIGHT_CORNER)

    # Vertical distances
    A = dist(p_upper_inner, p_lower_inner)
    B = dist(p_upper_outer, p_lower_outer)

    # Horizontal mouth width
    C = dist(p_left_corner, p_right_corner)

    if C == 0:
        return 0.0

    MAR = (A + B) / (2.0 * C)
    return MAR
