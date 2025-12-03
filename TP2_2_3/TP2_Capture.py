"""
Nom        : TP2_Capture.py
Rôle       : Récupère les données nutritionnelles via l'API OpenFoodFacts,
             puis automatise Firefox avec Selenium pour faire des captures d'écrans
             de plusieurs sites web et génère les métadonnées correspondantes.
Auteur     : Emma BARETS
Version    : V0.1 du 19/10/2025
Licence    : Réalisé dans le cadre du cours Outils Informatiques Collaboratifs
Dépendances: requests, json, time, selenium, PIL, geckodriver et il faut que les fichiers api_result.json et metadata.json soient dans le même dossier.
Usage      : 
    - Générer un fichier api_result.json avec les données d'un produit OpenFoodFacts
    - Générer des captures d'écran des sites listés dans 'urls'
    - Générer un fichier metadata.json contenant titre, URL et nom du screenshot
"""

import json  # Pour sauvegarder et lire des fichiers JSON
import time  # Attente du chargement des pages)
import requests  # Pour effectuer les requêtes HTTP vers l'API
from selenium import webdriver  # Pour automatiser le navigateur
from selenium.webdriver.firefox.service import Service  # Pour préciser le chemin du geckodriver
from selenium.webdriver.firefox.options import Options  # Pour configurer les options de Firefox


# ================================
# 1) API REQUEST (OpenFoodFacts)
# ================================
# On récupère les informations nutritionnelles d'un produit spécifique via l'API OpenFoodFacts
api_url = "https://world.openfoodfacts.org/api/v0/product/737628064502.json"
api_response = requests.get(api_url)

# On vérifie si la requête a réussi
if api_response.status_code == 200:
    product_data = api_response.json()  # Si OK, on convertit la réponse en JSON
else:
    product_data = {"status": "error"}  # Sinon, on indique une erreur

# On sauvegarde les données récupérées dans un fichier JSON pour plus tard
with open("api_result.json", "w") as f:
    json.dump(product_data, f, indent=4)


# ================================
# 2) Liste des URLs 
# ================================
# On définit les sites web à visiter pour générer les captures d'écran
urls = [
    "https://wiki.paris8-ied.net/fr/L1",
    "https://ied.univ-paris8.fr/",
    "https://www.python.org/",
    "https://www.wikipedia.org/",
    "https://www.selenium.dev/downloads/",
    "https://pyscript.net/",
    "https://jupyter.org/",
    "https://www.github.com/",
    "https://www.univ-paris8.fr/",
    "https://www.cnrs.fr/"
]


# ================================
# 3) Configuration de Selenium
# ================================
# On configure Firefox pour qu'il s'exécute en mode "headless" (c.a.d sans interface graphique)
options = Options()
options.add_argument("--headless")  # Permet de ne pas ouvrir de fenêtre

# On indique le chemin vers geckodriver pour que Selenium puisse contrôler Firefox
service = Service("/usr/local/bin/geckodriver")

# Initialisation du navigateur Firefox 
driver = webdriver.Firefox(service=service, options=options)


# ================================
# 4) Capture des screens + metadata
# ================================
metadata = []  # Liste pour stocker les métadonnées associées à chaque screenshot

# On parcourt chaque URL
for i, url in enumerate(urls, start=1):
    print(f"Ouverture : {url}")  # Affichage pour suivre le script

    driver.get(url)  # Selenium ouvre la page web
    time.sleep(3)  # Laisser le temps au site de se charger

    title = driver.title  # On récupère le titre de la page pour les métadonnées

    filename = f"screenshot_{i}.png"  # On définit le nom du fichier screenshot
    driver.save_screenshot(filename)  # Capture d'écran de la page

    # On stocke l'URL, le titre et le nom du fichier dans la liste des métadonnées
    metadata.append({
        "url": url,
        "titre": title,
        "screenshot": filename
    })

# Sauvegarde des métadonnées dans un fichier JSON pour utilisation future (ex Pyscript)
with open("metadata.json", "w") as f:
    json.dump(metadata, f, indent=4)

driver.quit()  # Fermeture propre du navigateur

# Messages de confirmation
print("Captures terminées !")
print("metadata.json généré")
print("api_result.json généré")
