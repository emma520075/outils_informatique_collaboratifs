"""
Nom        : test_opencv.py
Rôle       : Détection en temps réel des visages et des yeux via webcam
Auteur     : Emma BARETS (inspiré du code fourni par le professeur / annexe du cours)
Version    : V0.1 du 13/11/2025
Licence    : Réalisé dans le cadre du cours Outils Informatiques Collaboratifs
Dépendances: OpenCV (cv2)
Usage      :
    - Lancer le script
    - Une fenêtre s'ouvre avec le flux vidéo de la webcam
    - Les visages sont entourés de rectangles verts
    - Les yeux détectés dans la moitié supérieure du visage sont entourés de rectangles bleus
    - Appuyer sur "q" pour quitter
Description:
    Ce script capture la vidéo depuis la webcam, détecte les visages et les yeux
    avec les classificateurs Haar de OpenCV et affiche le résultat en temps réel.
"""


import cv2

# Chargement des modèles d'apprentissages
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye.xml"
)


# En fonction de votre confuguration changer la valeur 0 en 1 ou 2 ...
video_capture = cv2.VideoCapture(0)

while True:
    # récupération du flux d'images
    ret, frame = video_capture.read()

    # conversion en niveaux de gris et détection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray)

    # dessin d'un rectange autour du ou des visages reconnus
    for (x, y, w, h) in faces:
        cv2.rectangle(
            img=frame,
            pt1=(x, y),
            pt2=(x + w, y + h),
            color=(0, 255, 0),
            thickness=2,
        )

    # Région du visage
    roi_gray = gray[y:y+h, x:x+w]
    roi_color = frame[y:y+h, x:x+w]

    # Détection des yeux
    eyes = eye_cascade.detectMultiScale(
        roi_gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(20, 20)
    )

    # Filtrer pour ne garder que les yeux dans la moitié supérieure du visage
    for (ex, ey, ew, eh) in eyes:
        if ey + eh/2 < h/2:  # moitié supérieure
             cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 2)


    # Affichage du résultat
    cv2.imshow("Test OpenCV", frame)

    # si la touche "q" est pressée -> arrêt
    if cv2.waitKey(1) == ord("q"):
        break

video_capture.release()
cv2.destroyAllWindows()
