import numpy as np

# Temporary placeholder model
# Later we will replace this with a real trained FER/AffectNet model
def predict_face_emotion(image_bytes):
    emotions = ["happy", "sad", "angry", "neutral", "tired"]

    # generate random probabilities (placeholder)
    probs = np.random.rand(len(emotions))
    probs /= probs.sum()

    return {
        "emotion": emotions[int(np.argmax(probs))],
        "probs": probs.tolist()
    }
