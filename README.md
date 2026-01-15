# NeuroDrive <br>
### Real-Time Driver Fatigue Detection System
&nbsp;
NeuroDrive is a real-time, computer-vision-based driver fatigue detection system designed to enhance road safety by continuously monitoring driver alertness using a standard webcam. The system is fully non-intrusive, CPU-optimized, and capable of operating offline, making it suitable for academic, research, and real-world demonstration purposes.

By analyzing facial behavior such as eye closure, yawning, and head movements, NeuroDrive detects early signs of driver fatigue and provides timely alerts to help prevent road accidents.

---

## <br>🚗 Project Motivation
&nbsp;
Driver fatigue is one of the leading causes of road accidents worldwide, particularly during long-distance travel and night driving. Many existing fatigue detection systems rely on intrusive physiological sensors, expensive hardware, or computationally heavy deep-learning models.

NeuroDrive addresses these limitations by offering:
- A **lightweight, camera-based solution**
- **No wearable or intrusive sensors**
- **CPU-only processing**
- **Offline operation**

This makes NeuroDrive accessible, affordable, and practical for real-world use.

---

## <br>✨ Key Features

- Real-time fatigue monitoring using a standard webcam (25–30 FPS)
- MediaPipe-based 478-point facial landmark detection
- Multi-cue fatigue detection using:
  - Eye Aspect Ratio (EAR)
  - Mouth Aspect Ratio (MAR)
  - Head pose estimation
- Dynamic **Safety Score (0–100)** representing driver alertness
- Instant, multithreaded audio alert system
- Event logging with timestamps for fatigue analysis
- Modular and scalable architecture
- Fully offline and CPU-optimized execution

---

## 🧠 <br>Fatigue Indicators Explained
&nbsp;
NeuroDrive combines multiple behavioral and physiological cues to improve detection reliability:

- **Eye Aspect Ratio (EAR)**  
  Detects prolonged eye closure and microsleep events.

- **Mouth Aspect Ratio (MAR)**  
  Identifies yawning behavior.

- **Head Pose Estimation**  
  Detects nodding and sideways head tilts.

- **Safety Score**  
  A unified score (0–100) computed by combining all fatigue indicators to represent overall alertness.

---

## <br>🏗 System Architecture & Workflow
&nbsp;
The system follows an end-to-end modular pipeline:

### 🔄 Processing Pipeline

The NeuroDrive system follows a real-time, end-to-end processing pipeline to continuously monitor driver alertness:
&nbsp; <br> &nbsp;
```text
Webcam Input
     ↓
Frame Capture (OpenCV)
     ↓
Face Detection & Alignment
     ↓
Facial Landmark Extraction (MediaPipe)
     ↓
EAR / MAR / Head Pose Computation
     ↓
Fatigue Classification Logic
     ↓
Safety Score Calculation (0–100)
     ↓
Audio Alert Trigger (if unsafe)
     ↓
Event Logging & Monitoring


```

---

## <br>🧰 Technology Stack
&nbsp;
- **Programming Language:** Python 3.10+
- **Computer Vision:** OpenCV
- **Facial Landmark Detection:** Google MediaPipe
- **Backend Logic:** Python modules
- **Concurrency:** Python threading
- **Logging:** Text / CSV-based logs
- **Frontend (optional):** HTML, CSS, JavaScript

---

## <br>📁 Project Structure

```text
NeuroDrive/
│
├── backend/
│   └── drowsiness/
│       ├── alarm.py                  # Audio alert handling
│       ├── ear.py                    # Eye Aspect Ratio computation
│       ├── mar.py                    # Mouth Aspect Ratio (yawning detection)
│       ├── head_tilt.py              # Head pose estimation
│       ├── facemesh.py               # Facial landmark extraction (MediaPipe)
│       ├── webcam_monitor.py         # Real-time webcam processing loop
│       │
│       ├── alarm.wav                 # Alert sound file
│       ├── haarcascade_eye.xml        # Eye detection model
│       ├── haarcascade_frontalface_default.xml
│       ├── haarcascade_mcs_mouth.xml
│       └── face_landmark.tflite      # MediaPipe face landmark model
│
├── tests/
│   ├── test_face_landmarker.py        # Facial landmark tests
│   ├── test_facemesh.py               # Facemesh validation
│   └── test_facemesh_task.py          # Task-level testing
│
├── main.py                            # Application entry point
├── extract_model.py                  # Model extraction utilities
├── get-pip.py                        # Pip bootstrap script
├── print_path.py                     # Debug / path utilities
│
├── requirements.txt                  # Python dependencies
├── .gitignore                        # Git ignore rules
└── README.md                         # Project documentation

```
## <br>⚙️ Installation & Setup
&nbsp;
### <br>Prerequisites
- Python 3.10 or higher
- Working webcam
- Windows OS (for `winsound` support)

### Steps

```bash
git clone https://github.com/tejasvidev/NeuroDrive.git
cd NeuroDrive

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt


---

## 3️⃣ Output & Alerts

### Why this matters
Explains **what the user will actually see**.

### Paste this:

```markdown
## 📊 Output & Alerts

- Live webcam feed with facial landmark tracking
- Continuous monitoring of eye closure, yawning, and head movement
- Dynamic Safety Score (0–100) indicating driver alertness
- Audio alert triggered when unsafe fatigue levels are detected
- Fatigue events logged with timestamps for analysis


## ⚠️ Limitations

- Reduced accuracy under poor lighting conditions
- Performance degradation with partial face occlusion
- Fixed thresholds may require tuning for different users
- No distraction or gaze tracking in the current version
- CPU-only execution limits deep learning complexity


## 🚀 Future Enhancements

- Driver distraction and gaze tracking
- Emotion and stress detection
- Infrared camera support for night driving
- Personalized fatigue thresholds
- Mobile and embedded system deployment
- Integration with vehicle IoT and CAN bus systems

## 👨‍💻 Authors

- Tejasvi Dev – System Architecture, Backend Development, ML Integration  
- Shikha – Computer Vision, Testing, Documentation  

## 📜 License

This project is developed for academic and educational purposes under AKTU University.  
Reuse and modification are permitted with proper attribution to the authors.
