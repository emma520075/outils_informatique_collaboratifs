from typing import List, Tuple
import cv2
import numpy as np
from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel

app = FastAPI()

# Classifieurs pour visage et yeux
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

class Faces(BaseModel):
    faces: List[Tuple[int, int, int, int]]

class Eyes(BaseModel):
    eyes: List[Tuple[int, int, int, int]]

# Route POST existante pour détecter les visages (inchangée)
@app.post("/face-detection", response_model=Faces)
async def face_detection(image: UploadFile = File(...)) -> Faces:
    data = np.fromfile(image.file, dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_UNCHANGED)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray)

    if len(faces) > 0:
        return Faces(faces=faces.tolist())
    else:
        return Faces(faces=[])

# Nouvelle route POST pour détecter les yeux
@app.post("/eye-detection", response_model=Eyes)
async def eye_detection(image: UploadFile = File(...)) -> Eyes:
    data = np.fromfile(image.file, dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_UNCHANGED)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Détecte tous les visages pour ensuite détecter les yeux à l'intérieur
    faces = face_cascade.detectMultiScale(gray)
    all_eyes = []

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=5)
        for (ex, ey, ew, eh) in eyes:
            # On transforme les coordonnées des yeux pour être relatives à l'image entière
            all_eyes.append((x + ex, y + ey, ew, eh))

    return Eyes(eyes=all_eyes)

