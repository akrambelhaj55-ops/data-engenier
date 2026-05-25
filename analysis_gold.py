import pandas as pd
import os

def generate_gold_insights():
    print("📊 Génération des indicateurs clés (Zone Gold)...")
    
    # 1. Chargement de la zone Silver
    path_silver = "silver cleaned/offres_nettoyees.csv"
    if not os.path.exists(path_silver):
        print("❌ Erreur : Le fichier Silver est introuvable.")
        return

    df = pd.DataFrame(pd.read_csv(path_silver))

    # --- ANALYSE 1 : Focus sur Tanger ---
    df_tanger = df[df['ville'] == 'Tanger']
    salaire_median_tanger = df_tanger['salaire_clean'].median()
    
    # --- ANALYSE 2 : Types de contrats ---
    repartition_contrats = df['type_contrat'].value_counts(normalize=True) * 100

    # --- ANALYSE 3 : Compétences les plus demandées ---
    # On cherche les mots clés dans la description
    competences = ['Python', 'SQL', 'Power BI', 'Spark', 'Laravel', 'Machine Learning']
    stats_comp = {}
    for comp in competences:
        stats_comp[comp] = df['description'].str.contains(comp, case=False).sum()
    
    df_skills = pd.DataFrame(list(stats_comp.items()), columns=['Compétence', 'Nombre d\'offres'])
    df_skills = df_skills.sort_values(by='Nombre d\'offres', ascending=False)

    # 2. Sauvegarde des résultats pour le rapport
    os.makedirs("Gold_Analysis", exist_ok=True)
    
    # On crée un petit rapport de synthèse en CSV
    df_skills.to_csv("Gold_Analysis/top_competences.csv", index=False)
    
    # 3. Affichage des résultats pour ton rapport
    print("\n" + "="*40)
    print("📢 RÉPONSES POUR LE DRH DE MEXORA")
    print("="*40)
    print(f"💰 Salaire médian à TANGER : {salaire_median_tanger:.0f} DH")
    print("-" * 40)
    print("📝 Répartition des types de contrats :")
    print(repartition_contrats.to_string())
    print("-" * 40)
    print("🛠 Top des compétences demandées :")
    print(df_skills.to_string(index=False))
    print("="*40)
    
    print("\n✅ Les fichiers d'analyse sont prêts dans le dossier 'Gold_Analysis'.")

if __name__ == "__main__":
    generate_gold_insights()