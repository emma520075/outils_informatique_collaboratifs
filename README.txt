Ce dépôt contient l’ensemble des fichiers utilisés pour les différents exercices.
Chaque dossier correspond à un exercice et contient le code, les ressources nécessaires ainsi que les indications pour exécuter les programmes.



- Exercice 1.1 – Scripts Python (cours "Architectures des ordinateurs")

Dossier : script/
Il contient les 3 scripts Python du cours.
Ces fichiers ont été utilisés pour tester l’envoi dans le dépôt git, créer plusieurs commits, et vérifier le versionnement.

Prérequis

Aucun module externe n’est nécessaire : exécution simple avec Python suffit.

Exécution
python3 nom_du_script.py



- Exercice 1.2 – Serveur Minecraft

Dossier : serveur_minecraft/

Contient :

les fichiers utilisés pour créer le serveur Minecraft

la version Paper utilisée : paper-1.21.8-60.jar

Aucun code particulier à exécuter dans l’annexe, seulement les fichiers du serveur.




- Exercice 2.2 – API Open Food Facts

Dossier : TP2_2_1/

Contenu

TP2_API_food.py → récupère des produits depuis Open Food Facts et leurs informations nutritionnelles

TP2_API_food_graph.py → génère un graphique basé sur ces données

Prérequis

Modules (si non installés) :

pip install pandas requests plotly

Exécution
python3 TP2_API_food.py
python3 TP2_API_food_graph.py




Exercice 2.3 – Captures d’écran API

Dossier : TP2_2_3/

Contenu

10 captures d’écran

api_result.json (obligatoire)

metadata.json (obligatoire)

TP2_Capture.py

jupiter.ipynb (notebook)

Prérequis

Modules :

pip install selenium requests

Exécution

Les fichiers api_result.json et metadata.json doivent être dans le même dossier que TP2_Capture.py.

python3 TP2_Capture.py




- Exercice 3.1 – Données médicaments (BDPM)

Dossier : TP3_3_1/

Contenu

TP3_API_medoc.py → génération d’un fichier JSON contenant les médicaments

médicaments.json → fichier généré

TP3_fast_API.py → API FastAPI permettant la recherche dans les données

specialites.txt

Prérequis
pip install fastapi uvicorn

Exécution

Génération des données :

python3 TP3_API_medoc.py


Lancement de l’API FastAPI :
(les fichiers médicaments.json et specialites.txt doivent être dans le même dossier)

uvicorn api_medicaments:app --reload





- Exercice 3.2 – OpenCV & API FastAPI

Dossier : TP3_3_2/

L’archive complète est récupérable sur Moodle.

Contenu principal

test_opencv.py

eyes.py

detection.py

dossier images_input (à avoir pour tester)

Prérequis
pip install opencv-python numpy fastapi uvicorn pydantic

Tests
Test OpenCV
python3 test_opencv.py


Sortir : appuyer sur "q"

Test eyes.py

Un dossier images_input/ doit exister avec des images.

python3 eyes.py

API FastAPI (détection)
uvicorn detection:app --reload


Documentation Swagger :
 http://127.0.0.1:8000/docs





- Exercice 4.2 – Modification EXIF + Carte

Contenu :

app.py (application Streamlit)

une image dont les données GPS ont été modifiées

Prérequis
pip install streamlit pillow piexif pandas folium

Exécution

Méthode 1 — locale :

streamlit run app.py


Méthode 2 — via GitHub
(ouvrir avec Streamlit en ligne)





- Exercice 4.3 – Recherche dans 1 million de décimales de π

Fichiers :

one-million.txt (1 million de décimales)

pi_date.py (application Streamlit)

Prérequis
pip install streamlit

Important

Le fichier one-million.txt doit être dans le même dossier que pi_date.py.

Exécution
streamlit run pi_date.py
