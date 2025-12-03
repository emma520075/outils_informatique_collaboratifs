"""
Nom        : TP2_API_food_graph.py
Rôle       : Récupération des produits alimentaires via l'API Open Food Facts
             et génération d'un graphique interactif de la teneur en sucre
Auteur     : Emma BARETS
Version    : V0.1 du 18/10/2025
Licence    : Réalisé dans le cadre du cours Outils Informatiques Collaboratifs
Dépendances: requests, pandas, plotly
Usage      : Créer un DataFrame à partir des données de l'API, nettoyer les informations,
             puis générer un graphique interactif 'sucre_produits.html' avec Plotly
"""

import requests  # pour envoyer des requêtes HTTP à l'API Open Food Facts
import pandas as pd  # pour manipuler les données sous forme de DataFrame
from plotly.graph_objs import Bar  # pour créer des graphiques en barres avec Plotly
from plotly import offline  # pour générer des graphiques interactifs hors ligne

# Récupération des données depuis Open Food Facts

# Liste des catégories de produits que l'on souhaite analyser
categories = ["yaourts", "desserts"]

# Liste pour stocker tous les produits récupérés
all_products = []

# Limite du nombre de produits à récupérer par catégorie
limite_produits = 20

# Boucle sur chaque catégorie pour récupérer les produits
for cat in categories:
    # Construire l'URL de l'API pour la catégorie en cours
    url = f"https://fr.openfoodfacts.org/categorie/{cat}.json"
    
    # Envoyer la requête GET à l'API
    r = requests.get(url)
    
    # Vérifier que la requête a réussi
    if r.status_code == 200:
        # Convertir la réponse JSON en dictionnaire Python
        data = r.json()
        
        # Extraire la liste des produits, ou une liste vide si clé absente
        products = data.get('products', [])
        
        # Limiter le nombre de produits à 20
        limited_products = []
        for i, p in enumerate(products):
            if i >= limite_produits:  # si on dépasse la limite, ignorer
                continue
            limited_products.append(p)
        
        # Parcours de chaque produit limité
        for prod in limited_products:
            # Récupérer les informations souhaitées, avec valeurs par défaut si absentes
            nom = prod.get('product_name', 'Inconnu')
            marque = prod.get('brands', 'Inconnu')
            pays = prod.get('countries', 'Inconnu')
            nutriscore = prod.get('nutriscore_grade', 'n/a')
            nutriments = prod.get('nutriments', {})  # dictionnaire des nutriments
            sucre = nutriments.get('sugars_100g', 0.0)
            energie = nutriments.get('energy-kcal_100g', 0.0)
            
            # Ajouter le produit traité à la liste globale
            all_products.append({
                'categorie': cat,
                'nom': nom,
                'marque': marque,
                'pays': pays,
                'nutriscore': nutriscore,
                'sucre': sucre,
                'energie': energie
            })
    else:
        # Afficher un message si la requête a échoué
        print(f"Erreur pour {cat}: {r.status_code}")

# Création d'un DataFrame 
df_clean = pd.DataFrame(all_products)

# Ajouter une colonne de liens cliquables 
df_clean['url'] = ["https://fr.openfoodfacts.org/produit/" + str(i) for i in range(len(df_clean))]

# Préparation des listes pour Plotly
# Les produits en abscisse
product_links = [f"<a href='{row['url']}'>{row['nom']}</a>" for idx, row in df_clean.iterrows()]

# Les valeurs de sucre pour l'axe des ordonnées
sugars = df_clean['sucre'].tolist()

# Info-bulles pour afficher marque, Nutri-Score et énergie
labels = [f"Marque: {row['marque']}<br>Nutri-Score: {row['nutriscore']}<br>Énergie: {row['energie']} kcal"
          for idx, row in df_clean.iterrows()]

# Création du graphique en barres
data = [{
    'type': 'bar',  # type de graphique : barres verticales
    'x': product_links,  # produits sur l'axe X
    'y': sugars,  # valeurs de sucre sur l'axe Y
    'hovertext': labels,  # info-bulles
    'marker': {'color': 'rgb(60, 150, 200)', 'line': {'width': 1.5, 'color': 'rgb(25,25,25)'}},
    'opacity': 0.7  # transparence des barres
}]

# Définition des titres et des axes
layout = {
    'title': "Teneur en sucre des produits alimentaires",
    'xaxis': {'title': 'Produit (cliquez pour lien)'},
    'yaxis': {'title': 'Sucre (g/100g)'}
}

# Génération du graphique interactif
fig = {'data': data, 'layout': layout}
offline.plot(fig, filename='sucre_produits.html')

# Message pour indiquer que le graphique est généré
print("Graphique généré : 'sucre_produits.html'")
