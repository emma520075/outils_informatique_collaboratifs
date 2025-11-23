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
