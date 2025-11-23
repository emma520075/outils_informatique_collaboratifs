import csv
import json

# Nom du fichier source et du fichier de sortie
fichier_txt = "specialites.txt"
fichier_json = "medicaments.json"

# Définition des colonnes (correspond au fichier .txt)
colonnes = [
    "CIS", "DENOMINATION", "FORME_PHARMA", "VOIE_ADMINISTRATION",
    "STATUT_AUTORISATION", "PROCÉDURE", "COMMERCIALISATION", "DATE_AUTORISATION",
    "CHAMP_1", "CHAMP_2", "TITULAIRE", "CHAMP_3"
]

# Liste pour stocker les médicaments
medicaments = []

# Lecture du fichier .txt
with open(fichier_txt, encoding="utf-8") as f:
    reader = csv.reader(f, delimiter="\t")  # Tab comme séparateur
    for row in reader:
        # Vérification que la ligne a bien le nombre attendu de colonnes
        if len(row) == len(colonnes):
            medicament = {colonnes[i]: row[i] for i in range(len(colonnes))}
            medicaments.append(medicament)

# Limitation du jeu de données 
medicaments = medicaments[:50]

# Écriture dans un fichier JSON
with open(fichier_json, "w", encoding="utf-8") as f:
    json.dump(medicaments, f, ensure_ascii=False, indent=4)  # ensure_ascii=False c'est pour les accents

print(f"{len(medicaments)} médicaments ont été enregistrés dans {fichier_json}")
