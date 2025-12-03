"""
Nom        : eyes.py
Rôle       : Détection automatique de visages et d'yeux dans un dossier d'images
Auteur     : Emma BARETS
Version    : V0.1 du 11/11/2025
Licence    : Réalisé dans le cadre du cours Outils Informatiques Collaboratifs
Dépendances: OpenCV (cv2), os
Usage      :
    - Placer les images dans le dossier "images_input"
    - Les résultats avec rectangles dessinés seront enregistrés dans "images_output"
Description:
    Parcourt toutes les images d'un dossier, détecte les visages et les yeux avec
    les classificateurs Haar de OpenCV, et sauvegarde les images traitées.
    Les visages sont entourés de rectangles verts et les yeux de rectangles bleus.
"""

import cv2
import os

# Définir le dossier contenant les images
input_folder = "images_input"  # dossier avec vos images
output_folder = "images_output"  # dossier pour enregistrer les résultats
os.makedirs(output_folder, exist_ok=True)  # créer le dossier de sortie si inexistant

# Charger les classificateurs Haar pour visage et yeux
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

# Parcourir toutes les images du dossier
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):  # filtrer les fichiers image
        image_path = os.path.join(input_folder, filename)
        img = cv2.imread(image_path)  # lire l'image
        if img is None:
            print(f"Impossible de lire l'image {filename}")
            continue

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # conversion en niveaux de gris

        # Détection des visages
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        # Pour chaque visage détecté, détecter les yeux
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)  # rectangle vert autour du visage
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = img[y:y+h, x:x+w]

            eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=5, minSize=(15, 15))
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)  # rectangle bleu pour les yeux

        # Enregistrer l'image avec les rectangles dessinés
        output_path = os.path.join(output_folder, filename)
        cv2.imwrite(output_path, img)
        print(f"Traitement terminé pour {filename}, résultat sauvegardé dans {output_path}")
