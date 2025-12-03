"""
Nom        : TP3_API_medoc.py
Rôle       : API FastAPI pour consulter les médicaments français
Auteur     : Emma BARETS
Version    : V0.1 du 27/10/2025
Licence    : Réalisé dans le cadre du cours Outils Informatiques Collaboratifs
Dépendances: fastapi, json et d'avoir le fichier medicaments.json dans le même dossier.
Usage      : Fournir les routes /medicaments et /medicaments/{nom} pour interroger les données de médicaments
Description:
    Cette API permet de consulter un jeu de données de médicaments français.
    Les données sont stockées dans un fichier JSON généré à partir des fichiers bruts
    téléchargés depuis la BDPM.
    L'application propose deux routes principales :
        - /medicaments : renvoie la liste complète des médicaments
        - /medicaments/{nom} : renvoie les médicaments dont le nom contient le terme recherché
"""

# Importation des bibliothèques nécessaires
from fastapi import FastAPI
import json

# Création de l'application FastAPI
app = FastAPI(
    title="API Médicaments Français",
    description="API RESTful pour consulter les médicaments français issus de la BDPM",
    version="1.0"
)

# Chargement du fichier JSON contenant les médicaments
# Note : Ce fichier fichier est générer à partir du fichier .txt de la BDPM
with open("medicaments.json", "r", encoding="utf-8") as f:
    medicaments = json.load(f)

# Route principale pour renvoyer tous les médicaments
@app.get("/medicaments")
def get_all_medicaments():
    """
    Renvoie l'intégralité des médicaments présents dans le fichier JSON.
    Retour : liste de dictionnaires, chaque dictionnaire représente un médicament.
    """
    return medicaments

# Route pour rechercher un médicament par nom
@app.get("/medicaments/{nom}")
def get_medicament_by_name(nom: str):
    """
    Recherche les médicaments dont le nom contient la chaîne 'nom'.
    Paramètre :
        nom (str) : texte à rechercher dans le nom des médicaments
    Retour : liste de dictionnaires correspondant aux résultats filtrés
    """
    nom = nom.lower()  # mise en minuscules pour ignorer la casse
    resultats = [m for m in medicaments if nom in m["Nom"].lower()]
    return resultats
