import mediapipe as mp
import pkgutil

model_bytes = pkgutil.get_data('mediapipe', 'modules/face_landmark/face_landmark.tflite')

with open("face_landmark.tflite", "wb") as f:
    f.write(model_bytes)

print("Saved model size:", len(model_bytes), "bytes")
