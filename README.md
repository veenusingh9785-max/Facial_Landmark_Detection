# 👨‍💻 Facial Landmark Detection Using Python

## 📌 Project Overview

Facial Landmark Detection is a Computer Vision project developed using Python, OpenCV, and MediaPipe.

This project detects important facial points in real time using a webcam. It identifies facial landmarks around the eyes, nose, and mouth.

The project uses Google's MediaPipe Face Landmarker model to detect up to 478 facial landmarks on a human face.

## 🚀 Features

- Real-time face landmark detection.
- Detects up to 478 facial landmarks.
- Eye landmark detection.
- Nose landmark detection.
- Mouth landmark detection.
- Real-time webcam integration.
- Highlights facial points using different colors.
- Save detected facial images.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Computer Vision

## 📂 Project Structure

```text
Facial_Landmark_Detection/
│
├── main.py
├── detector.py
├── config.py
├── download_model.py
├── requirements.txt
├── README.md
│
├── models/
│   └── face_landmarker.task
│
└── output/
```

## ⚙️ Installation

### Step 1: Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open Project Folder

```bash
cd Facial-Landmark-Detection
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Download MediaPipe Model

```bash
python download_model.py
```

### Step 5: Run the Project

```bash
python main.py
```

## 🎮 Controls

| Key | Function                   |
| --- | -------------------------- |
| Q   | Exit the application       |
| S   | Save detected facial image |

## 🧠 How It Works

1. OpenCV captures live video through the webcam.
2. The captured frame is converted from BGR to RGB.
3. MediaPipe processes the image.
4. The AI model detects facial landmarks.
5. Landmark coordinates are extracted.
6. OpenCV draws points around the eyes, nose, and mouth.
7. The final output is displayed in real time.

## 🎯 Applications

- Face tracking systems.
- Eye blink detection.
- Facial expression analysis.
- Drowsiness detection.
- Human-computer interaction.
- Face-based applications.

## 🔮 Future Improvements

- Eye Blink Detection.
- Smile Detection.
- Mouth Opening Detection.
- Head Pose Estimation.
- Facial Expression Recognition.

## 👨‍💻 Author

**Bhavneet Singh**

Python Developer | Computer Vision | AI & Machine Learning

## ⭐ Support

If you find this project useful, please give this repository a star on GitHub!
