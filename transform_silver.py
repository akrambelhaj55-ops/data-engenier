import pandas as pd
import json
import os
import re

def clean_salary(salary):
    """Extrait un nombre propre à partir d'un texte de salaire."""
    if pd.isna(salary) or salary is None:
        return None
    
    if isinstance(salary, (int, float)):
        return float(salary)
    
    salary_str = str(salary).lower()
    text_to_search = salary_str.replace(' ', '').replace(',', '')
    
    # re.findall renvoie une LISTE (ex: ['15000'])
    numbers = re.findall(r'\d+', text_to_search)
    
    if not numbers or len(numbers) == 0:
        return None

    # ICI ÉTAIT L'ERREUR : On ajoute pour prendre le chiffre dans la liste
    try:
        valeur_trouvee = float(numbers) 
        
        if 'k' in salary_str:
            return valeur_trouvee * 1000
        
        return valeur_trouvee
    except:
        return None

def clean_data():
    print("🧹 Nettoyage des données en cours...")
    path_bronze = "bronze raw/offres_maroc_brut.json"
    
    if not os.path.exists(path_bronze):
        print(f"❌ Erreur : Fichier {path_bronze} introuvable.")
        return

    with open(path_bronze, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    df = pd.DataFrame(data)

    # 1. Normalisation des villes
    mapping_villes = {
        'tanger': 'Tanger', 'TANGIER': 'Tanger', 'tangier': 'Tanger',
        'casa': 'Casablanca', 'Casa': 'Casablanca', 'casablanca': 'Casablanca'
    }
    df['ville'] = df['ville'].astype(str).replace(mapping_villes)
    df['ville'] = df['ville'].str.capitalize()

    # 2. Nettoyage des salaires
    df['salaire_clean'] = df['salaire'].apply(clean_salary)

    # 3. Sauvegarde en CSV
    os.makedirs("silver cleaned", exist_ok=True)
    output_path = "silver cleaned/offres_nettoyees.csv"
    df.to_csv(output_path, index=False, encoding="utf-8")
    
    print(f"✅ Succès ! Zone Silver mise à jour.")
    print(f"📍 Fichier créé : {output_path}")

if __name__ == "__main__":
    clean_data()