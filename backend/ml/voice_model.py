import numpy as np

# Temporary placeholder model
# Later we will replace this with a real wav2vec2-based SER model
def predict_voice_emotion(audio_bytes):
    emotions = ["happy", "sad", "angry", "neutral", "tired"]

    # generate random probabilities (placeholder)
    probs = np.random.rand(len(emotions))
    probs /= probs.sum()

    return {
        "emotion": emotions[int(np.argmax(probs))],
        "probs": probs.tolist()
    }
