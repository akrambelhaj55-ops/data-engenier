# Mexora RH Intelligence · Emploi IT au Maroc

Mexora prévoit de recruter cinq profils data en six mois. Pour préparer ces recrutements, ce miniprojet explore trois questions RH. Où se concentrent les offres ? Quelle est la part du CDI et du freelance ? Quelles compétences reviennent dans les annonces ?

Le projet transforme **50 offres simulées** en indicateurs RH et en un tableau de bord interactif. Il illustre le fonctionnement d’un Data Lake local en trois zones avec Python, pandas et Plotly. Les chiffres décrivent uniquement le jeu de démonstration.

![Tableau de bord Mexora avec les offres par ville, les salaires, les contrats et les compétences](Gold_Analysis/dashboard_final.png)

Pour explorer les graphiques sans installer Python, téléchargez le [tableau de bord HTML](Gold_Analysis/dashboard_final.html) depuis GitHub avec **Download raw file**, puis ouvrez le fichier dans votre navigateur.

## Résultats du jeu fourni

D’après les [offres nettoyées](silver%20cleaned/offres_nettoyees.csv) du 17 avril 2026, Tanger et Casablanca regroupent **33 offres sur 50**, soit **66 %** de l’échantillon.

| Indicateur | Résultat |
| --- | --- |
| Offres par ville | Tanger 19 · Casablanca 14 · Rabat 10 · Marrakech 7 |
| Types de contrats | CDI 26 % · Freelance 16 % · CDD 20 % · Indifférent 38 % |
| Compétences | Python et SQL apparaissent chacun dans les 50 descriptions. |
| Salaires exploitables | 8 sur 50 au total, aucun sur les 19 postes à Tanger |

**Peut-on estimer le salaire médian d’un Data Engineer à Tanger ?** Le script agrège tous les métiers de la ville. Dans le CSV fourni, la colonne `salaire_clean` est vide pour toutes les offres de Tanger. Le résultat `NaN` indique donc une médiane indisponible.

**Pourquoi Python et SQL arrivent-ils à égalité ?** Le générateur insère ces deux compétences dans chaque description. Le [classement des six compétences](Gold_Analysis/top_competences.csv) permet de vérifier le comptage par mots-clés. Une comparaison de la demande réelle nécessiterait des annonces plus variées.

## Du JSON au tableau de bord

| Zone | Script | Traitement et sortie |
| --- | --- | --- |
| Bronze | [generate_bronze.py](generate_bronze.py) | Génère des offres avec des variantes de noms de villes et plusieurs formats de salaire. Le [JSON brut](bronze%20raw/offres_maroc_brut.json) conserve les valeurs d’origine. |
| Silver | [transform_silver.py](transform_silver.py) | Regroupe notamment `Casa` sous `Casablanca` et `TANGIER` sous `Tanger`. Ajoute `salaire_clean` et enregistre les offres en CSV. |
| Gold | [analysis_gold.py](analysis_gold.py) | Affiche la médiane à Tanger, la répartition des contrats et le classement des compétences. Exporte ce classement en CSV. |
| Visualisation | [dashboard_mexora.py](dashboard_mexora.py) | Lit directement le CSV Silver et produit les graphiques dans `Gold_Analysis/` aux formats HTML et, si disponible, PNG. |

Le nettoyage conserve les salaires déjà numériques. Pour les montants en texte comme `13 000 DH` ou `Entre 12k et 19k`, la fonction `clean_salary` tente de convertir toute la liste renvoyée par `re.findall` en nombre. La conversion échoue et laisse la valeur vide. Ces offres restent incluses dans les statistiques par ville et par contrat.

## Exécution locale

Avec Git et Python 3, lancez les commandes suivantes sous macOS ou Linux.

```bash
git clone https://github.com/akrambelhaj55-ops/data-engenier.git
cd data-engenier
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas "plotly>=6.1.1"
```

Sous Windows PowerShell, utilisez `py -m venv .venv` puis `.\.venv\Scripts\Activate.ps1` pour créer et activer l’environnement.

### Retrouver les résultats publiés

Depuis la racine du dépôt, utilisez le CSV Silver déjà fourni.

```bash
python analysis_gold.py
python dashboard_mexora.py
```

Le premier script affiche les indicateurs dans le terminal. Le second crée `Gold_Analysis/dashboard_final.html`. L’export PNG est facultatif et nécessite Kaleido ainsi qu’un navigateur Chrome ou Chromium compatible. Si cet export échoue, le fichier HTML reste disponible.

### Relancer toute la chaîne

La première commande remplace les données brutes par un nouvel échantillon aléatoire. Les étapes suivantes mettent à jour les fichiers dérivés. Les résultats peuvent donc changer à chaque exécution.

```bash
python generate_bronze.py
python transform_silver.py
python analysis_gold.py
python dashboard_mexora.py
```

## Contexte pédagogique

[Miniprojet 2 — Data Lake & Analyse du marché de l’emploi IT au Maroc](https://hzili.notion.site/Miniprojet-2-Data-Lake-Analyse-du-March-de-l-Emploi-IT-au-Maroc-311a179ccef4806f9fccdf25a7fabdbf)
