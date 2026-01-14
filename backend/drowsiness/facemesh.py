import cv2
import numpy as np
import tensorflow as tf

class FaceMeshDetector:
    def __init__(self, model_path="backend/drowsiness/models/face_landmark.tflite"):

        print(">>> Loading TFLite FaceMesh Model...")

        # Load TFLite model
        self.interpreter = tf.lite.Interpreter(model_path=model_path)
        self.interpreter.allocate_tensors()

        self.input_details = self.interpreter.get_input_details()
        self.output_details = self.interpreter.get_output_details()

        print(">>> FaceMesh Model Loaded Successfully!")

    def get_landmarks(self, frame):
        h, w = frame.shape[:2]

        # Preprocess (192x192 RGB)
        img = cv2.resize(frame, (192, 192))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        input_data = np.expand_dims(img.astype(np.float32), axis=0)

        # Set model input
        self.interpreter.set_tensor(self.input_details[0]['index'], input_data)

        # Run the model
        self.interpreter.invoke()

        # Get output → (468, 3)
        output = self.interpreter.get_tensor(self.output_details[0]['index'])
        output = output.reshape(468, 3)

        # Convert normalized coords → pixel coords
        points = [(int(x * w), int(y * h)) for (x, y, z) in output]

        return points
