import cv2
import os
import numpy as np


recognizer = cv2.face.LBPHFaceRecognizer_create()


face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def load_faces():
    faces, labels, names = [], [], []
    data_dir = "faces"
    os.makedirs(data_dir, exist_ok=True)
    current_id = 0

    for filename in os.listdir(data_dir):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            path = os.path.join(data_dir, filename)
            img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
            faces.append(img)
            labels.append(current_id)
            names.append(os.path.splitext(filename)[0])
            current_id += 1

    return faces, labels, names



faces, labels, names = load_faces()
if faces:
    recognizer.train(faces, np.array(labels))


camera = cv2.VideoCapture(0)

print("🎥 Sistem başlatıldı")
print("➡ 'E' tuşu: Yeni yüz ekle")
print("➡ 'Q' tuşu: Çıkış yap")

while True:
    ret, frame = camera.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    detected_faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in detected_faces:
        roi_gray = gray[y:y+h, x:x+w]

        if len(faces) > 0:
            label, confidence = recognizer.predict(roi_gray)
            name = names[label] if confidence < 70 else "Unknown"
        else:
            name = "Unknown"

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow("Face Recognition System", frame)

    key = cv2.waitKey(1) & 0xFF

    
    if key == ord("e"):
        name = input("Yeni kişinin ismi: ").strip()
        if name:
            path = os.path.join("faces", f"{name}.jpg")
            for (x, y, w, h) in detected_faces:
                roi_gray = gray[y:y+h, x:x+w]
                cv2.imwrite(path, roi_gray)
                print(f"✅ '{name}' eklendi: {path}")
                break
            
            faces, labels, names = load_faces()
            recognizer.train(faces, np.array(labels))

    
    elif key == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
