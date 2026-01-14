def compute_safety_score(
    ear, mar, roll, pitch,
    drowsy, yawning, head_drop,
    eye_closed_frames, yawn_frames
):
    """
    Returns a safety score from 0 to 100.
    Higher = safer.
    """

    score = 100

    # ---- EYE-BASED PENALTIES ----
    if drowsy:
        score -= 25
    score -= min(eye_closed_frames, 30) * 0.5   # long eye closure penalty

    # ---- YAWN-BASED PENALTIES ----
    if yawning:
        score -= 15
    score -= min(yawn_frames, 30) * 0.3        # long yawn penalty

    # ---- HEAD TILT PENALTIES ----
    score -= abs(roll) * 0.2        # left/right leaning
    score -= max(0, pitch - 20) * 0.3    # forward head drop

    # Bound score
    score = max(0, min(100, score))

    return score
