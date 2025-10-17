## Face Recognition System with Real-Time Addition

---

A simple Python-based face recognition system using OpenCV.
It can detect faces, recognize known faces, and add new faces in real-time using the camera.

---

## Features

- Real-time face detection using your webcam.
- Recognizes previously added faces.
- Add new faces on-the-fly by pressing “E” and entering a name.
- Displays the name of the recognized face below the rectangle.
- Press “Q” to quit the program.

---

## Prerequisites

Python 3.8+
pip package manager

Install required Python packages:
```
pip install opencv-contrib-python numpy
```


⚠️ Make sure to install opencv-contrib-python, not just opencv-python,
because cv2.face module is included only in the contrib version.

---

## Usage

1. Clone the repository or download the project.

2. Make sure you have a folder named faces/ in the project directory.
Add known faces as images (.jpg, .jpeg, or .png).

Example structure:

```
project/
├── main.py
└── faces/
    ├── ali.jpg
    ├── vusal.jpeg
    └── nigar.png
```

3.Run the program:
```
python main.py
```

4. Controls during execution:

E → Add a new face
Q → Quit the program

When adding a new face, the program will ask for the person's name and save the face automatically in the faces/ folder.
Next time the same person appears, their name will be displayed in real-time.

---

## How It Works

- Face Detection – Uses OpenCV's Haar Cascade Classifier.
- Face Recognition – Uses LBPH (Local Binary Patterns Histogram) recognizer.
- Adding New Faces – Captures a new face from the camera and retrains the model automatically.

---

## Notes

- The program works with .jpg, .jpeg, and .png images.
- Ensure the face is clearly visible for better recognition accuracy.
- Confidence threshold is set to 70 (lower means stricter matching).


License

This project is open-source under the MIT License.
