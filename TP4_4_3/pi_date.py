"""
Nom        : pi_date.py
Rôle       : Script Streamlit pour rechercher une date dans les décimales de Pi,
             calculer le jour de naissance et effectuer des test sur Pi
Auteur     : Emma BARETS
Version    : V0.1 du 02/12/2025
Licence    : Réalisé dans le cadre du cours Outils Informatiques Collaboratifs
Dépendances: streamlit, datetime et nécessite le fichier one-million.txt dans le même dossier
Usage      : Lancer avec Streamlit : streamlit run pi_date.py
"""


import streamlit as st
from datetime import datetime

@st.cache_data
def load_pi_decimals(): # Pour charger le fichier des décimales de Py
    with open("one-million.txt", "r") as file:
        decimals = file.read().replace("\n", "")  # Supp les retours à la ligne
    return decimals

def main():
    st.title("Recherche dans le million de décimales de Pi")

    pi_decimals = load_pi_decimals()

    date_str = st.text_input("Entrez votre date (format JJMMAAAA)")

    if len(date_str) == 8 and date_str.isdigit(): # Si la date fait bien 8 caractères
        pos = pi_decimals.find(date_str) # Alors on lance la recherche
        if pos != -1:
            st.success(f"Date trouvée à la position {pos} dans les décimales de Pi.") # Si la date est trouvée on affiche sa position
        else:
            st.error("Date non trouvée dans les décimales.") # On affiche ceci si la date n'est pas trouvée 
    else:
        st.info("Veuillez saisir une date au format JJMMAAAA.") # Si la date fait + ou - de 8 caractères, on demande une nouvelle date 

   # Ajout de la saisie et calcul du jour de naissance
    date_str = st.text_input("Entrez votre date de naissance (JJMMAAAA)") # Nouvelle zone pour rentrer la date

    if len(date_str) == 8 and date_str.isdigit(): # Même chose que pour le code précédent, il faut 8 lettres exactement
        try:
            jour = int(date_str[:2]) # Obtenir les deux 1er caractères de la chaine + convertir en entier pour le jour
            mois = int(date_str[2:4]) # Obtenir les caractères aux positions 2 et 3 pour le mois + convertir en entier 
            annee = int(date_str[4:]) # Tout les caractères à partir de la position 4 jusqu'à la fin pour l'année + convertir en entier 
            date_obj = datetime(annee, mois, jour)
            jour_semaine = date_obj.strftime("%A") # Récupére le nom complet du jour de la semaine
            st.success(f"Vous êtes né un {jour_semaine}.")
        except ValueError:
            st.error("Date invalide. Veuillez vérifier le format et les valeurs saisies.")
    else:
        st.info("Veuillez saisir une date au format JJMMAAAA.")

    # Calcul de la somme des 20 premières décimales de Pi
    sum_20 = sum(int(a) for a in pi_decimals[:20])  # 'a' est chaque chiffre dans les 20 premiers caractères

    # Calcul de la somme des 12^2 = 144 premières décimales de Pi
    sum_144 = sum(int(a) for a in pi_decimals[:144])  # 'a' est chaque chiffre dans les 144 premiers caractères

    # Affichage des résultats 
    st.text(f"Somme des 20 premières décimales de Pi : {sum_20}")
    st.text(f"Somme des 144 premières décimales de Pi : {sum_144}")

    st.title("Vidéo d'explication sur le fait que la somme infinie des nombres entiers naturels est égale à -1/12")

    st.video("https://www.youtube.com/watch?v=xqTWRtNDO3U")

if __name__ == "__main__":
    main()

