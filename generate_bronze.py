import json
import random
import os
from datetime import datetime

# 1. Configuration des données réalistes pour le Maroc
villes = ["Tanger", "Casablanca", "Rabat", "tanger", "Casa", "TANGIER", "Marrakech"]
entreprises = ["TechMorocco", "DataSolutions MA", "Maroc Telecom", "Attijariwafa", "IndusTanger", "Alkimiy"]
postes = ["Data Engineer", "Data Scientist", "Data Analyst", "Développeur BI", "Expert Big Data"]
contrats = ["CDI", "Freelance", "CDD", "Indifférent"]

def generate_fake_data(n=50):
    data = []
    for i in range(n):
        # On simule des salaires variés (certains sont des textes, d'autres des nombres)
        salaires_possibles = [
            f"{random.randint(10, 25)} 000 DH",
            f"Entre {random.randint(8, 12)}k et {random.randint(15, 20)}k",
            "A négocier",
            random.randint(12000, 30000)
        ]
        
        offre = {
            "id_offre": f"OFFRE-{i+1000}",
            "titre": random.choice(postes),
            "entreprise": random.choice(entreprises),
            "ville": random.choice(villes), # Ici on a des doublons "Tanger"/"tanger" exprès
            "salaire": random.choice(salaires_possibles),
            "type_contrat": random.choice(contrats),
            "description": f"Nous recherchons un profil expert en Python et SQL pour notre bureau à {random.choice(villes)}.",
            "date_publication": datetime.now().strftime("%Y-%m-%d"),
            "source": "Simulation_Web_Scraping"
        }
        data.append(offre)
    return data

if __name__ == "__main__":
    # Création du dossier bronze raw s'il n'existe pas
    os.makedirs("bronze raw", exist_ok=True)
    
    # Génération
    offres = generate_fake_data(50)
    
    # Sauvegarde
    path = "bronze raw/offres_maroc_brut.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(offres, f, ensure_ascii=False, indent=4)
        
    print(f"✅ Succès ! 50 offres 'brutes' générées dans : {path}")
    print("⚠️  Note : Ces données contiennent des erreurs de saisie volontaires pour l'étape Silver.")