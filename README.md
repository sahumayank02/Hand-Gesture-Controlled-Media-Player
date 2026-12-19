# 🎵 Hand Gesture Controlled Media Player

A real-time computer vision project that allows users to control media playback using hand gestures without touching a keyboard or mouse.

The application uses Python, OpenCV and MediaPipe to detect hand landmarks, count fingers and recognize gestures. PyAutoGUI is used to execute media control commands.

## 🚀 Project Overview

The Hand Gesture Controlled Media Player provides a touchless way to interact with media applications using hand gestures captured through a webcam.

It detects hand movements in real time and performs different media operations based on the number of fingers detected.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- Computer Vision

## ✨ Key Features

- Real-time hand detection using webcam.
- Hand landmark tracking.
- Finger counting and gesture recognition.
- Play/Pause media playback.
- Increase and decrease volume.
- Navigate to next and previous tracks.
- Touchless media interaction.

## 👋 Gesture Controls

| Hand Gesture | Finger Count | Action |
|---|---:|---|
| Closed Fist | 0 | Play/Pause |
| One Finger | 1 | Volume Up |
| Two Fingers | 2 | Volume Down |
| Three Fingers | 3 | Next Track |
| Four Fingers | 4 | Previous Track |
| Open Palm | 5 | Play/Pause |



## 📂 Project Structure

```text
Hand-Gesture-Controlled-Media-Player/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── hand_landmarker.task
│
└── screenshots/
    ├── 01_Demo Grid.png
  
```
## 📸 Project Screenshots 
[screenshots]/(Demo Grid.png)

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/sahumayank02/Hand-Gesture-Controlled-Media-Player.git
```

### Step 2: Navigate to Project Folder

```bash
cd Hand-Gesture-Controlled-Media-Player
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Download MediaPipe Model

Download the Hand Landmarker model:

[Download Hand Landmarker Model](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task)

Place `hand_landmarker.task` inside the project folder.

### Step 5: Run the Application

```bash
python main.py
```

Press `Q` to exit the application.

## 📋 System Requirements

- Python 3.9–3.14 (depending on MediaPipe package compatibility).
- Webcam.
- Windows/Linux/macOS.
- Internet connection for initial package and model downloads.

## 🔮 Future Enhancements

- Add custom hand gesture recognition.
- Implement brightness control.
- Improve finger-counting accuracy.
- Add a graphical user interface.
- Support additional media applications.

## 👨‍💻 Author

**Mayank Sahu**

B.Tech – Computer Science and Engineering (AIML)

GitHub: [sahumayank02](https://github.com/sahumayank02)

---

⭐ If you find this project interesting, consider giving it a star!
