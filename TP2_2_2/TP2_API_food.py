"""
Nom        : TP2_API_food.py
Rôle       : Récupération et analyse de données nutritionnelles via l'API Open Food Facts
Auteur     : Emma BARETS
Version    : V0.1 du 16/10/2025
Licence    : Réalisé dans le cadre du cours Outils Informatiques Collaboratifs
Dépendances : requests, pandas
Usage      : Récupérer les produits d'une catégorie, nettoyer les données et calculer les moyennes de sucre et énergie par catégorie
"""

import requests      # Pour envoyer des requêtes HTTP à l'API
import pandas as pd  # Pour manipuler les données sous forme de tableau

def get_products(url, category, limite_produits=20):
    """
    Récupère les produits d'une catégorie et extrait les informations nutritionnelles demandées.
    
    Paramètres :
    - url : lien API Open Food Facts pour la catégorie (yaourt et desserts chocolatées)
    - category : nom de la catégorie (ex: "Yaourts")
    - limite_produits : nombre maximum de produits à récupérer 
    
    Retourne :
    - Liste de dictionnaires contenant les informations des produits
    """
    response = requests.get(url)  # Envoi de la requête à l'API
    if response.status_code != 200:
        print(f"Erreur pour la catégorie {category}")
        return []

    products = response.json().get("products", [])  # Récupération des produits

    # Limite le nombre de produits récupérés sans utiliser break
    limited_products = []
    for i, p in enumerate(products):
        if i < limite_produits:
            limited_products.append(p)

    product_list = []

    # Parcours des produits pour extraire les informations importantes
    for p in limited_products:
        nutriments = p.get("nutriments", {})  # Récupération des nutriments si disponibles
        product_info = {
            "categorie": category,                     # Catégorie du produit
            "nom": p.get("product_name", "Inconnu"),   # Nom du produit
            "marque": p.get("brands", "Inconnu"),      # Marque
            "sucre": nutriments.get("sugars_100g", None),       # Sucre en g/100g
            "energie": nutriments.get("energy-kcal_100g", None),# Energie en kcal/100g
            "nutriscore": p.get("nutriscore_grade", "N/A")      # Nutri-Score (A à E)
        }
        product_list.append(product_info)

    return product_list

# Liens API pour chaque catégorie
yaourts_url = "https://world.openfoodfacts.org/category/yogurts.json"
desserts_url = "https://world.openfoodfacts.org/category/chocolate-desserts.json"

# Nombre maximum de produits à récupérer par catégorie
limite_produits = 20

# Récupération des données pour chaque catégorie
yaourts_data = get_products(yaourts_url, "Yaourts", limite_produits)
desserts_data = get_products(desserts_url, "Desserts chocolatés", limite_produits)

# Combinaison des deux catégories en une seule liste
all_products = yaourts_data + desserts_data

# Création d'un DataFrame pour manipuler les données facilement
df = pd.DataFrame(all_products)

# Suppression des produits sans valeur pour le sucre ou l'énergie
df_clean = df.dropna(subset=["sucre", "energie"])

# Calcul des moyennes de sucre et d'énergie par catégorie
moyennes = df_clean.groupby("categorie")[["sucre", "energie"]].mean()

# Affichage des résultats
print("Données :")
print(df_clean.head(10))  # Affiche les 10 premiers produits

print("\nMoyennes par catégorie :")
print(moyennes)

