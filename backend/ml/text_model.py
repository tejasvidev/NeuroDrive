import numpy as np

# Temporary placeholder model
# Later we will replace this with a real transformer model (e.g., DistilBERT fine-tuned on GoEmotions)
def predict_text_emotion(text):
    emotions = ["happy", "sad", "angry", "neutral", "tired"]

    # generate random probabilities (placeholder)
    probs = np.random.rand(len(emotions))
    probs /= probs.sum()

    return {
        "emotion": emotions[int(np.argmax(probs))],
        "probs": probs.tolist()
    }
