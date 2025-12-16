# Projet BI Northwind

Ce projet vise à concevoir une solution BI complète basée sur la base de données Northwind (SQL Server et Access).
Il inclut un processus ETL en Python, une analyse des données et un tableau de bord.

## Objectif

Concevoir un entrepôt de données et un tableau de bord pour analyser les ventes, les clients et les produits de Northwind.
Le projet est réalisé individuellement.

## Structure du Projet

- `/data` : Données sources (Access, SQL) et données traitées par l'ETL.
- `/scripts` : Scripts Python pour l'extraction, la transformation et le chargement (ETL).
- `/notebooks` : Jupyter Notebooks pour l'analyse exploratoire et la visualisation (KPIs).
- `/reports` : Rapports détaillés (PDF) et documentation.
- `/figures` : Graphiques et images extraits lors de l'analyse.
- `/video` : Vidéo de présentation finale.

## Prérequis Techniques

- Python 3.8+
- Bibliothèques : pandas, numpy, matplotlib, seaborn, sqlalchemy, pyodbc (ou équivalent pour Access).

## Instructions d'Exécution

### 1. Installation des dépendances
```bash
pip install -r requirements.txt
```

Voir `INSTALLATION.md` pour plus de détails.

### 2. Exécution de l'ETL
```bash
python scripts/etl.py
```
Ceci va extraire les données de `Northwind 2012.accdb`, les transformer en schéma dimensionnel, 
et sauvegarder les résultats dans `/data/processed/`.

### 3. Analyse des données
```bash
jupyter notebook notebooks/analyse_northwind.ipynb
```
Ouvrir et exécuter le notebook pour générer les visualisations et le tableau de bord.

### 4. Lancer le dashboard interactif
```bash
python scripts/dashboard.py
```
Ouvrir http://127.0.0.1:8050/ dans votre navigateur pour accéder au dashboard interactif avec filtres.

### 5. Générer les graphiques pour le rapport
```bash
python scripts/generate_report_figures.py
```
Crée 9 graphiques PNG/PDF professionnels dans `/figures/` pour le rapport.

### 6. Analyser la base (optionnel)
```bash
python scripts/analyze_data_sources.py
```

## Structure des Données

Le projet utilise un **schéma en étoile** avec:
- **Table de faits**: FactSales (ventes détaillées)
- **Dimensions**: DimCustomers, DimProducts, DimEmployees, DimTime, DimShippers

Pour plus de détails, voir `data/SCHEMA_ANALYSIS.md`.

## Auteur

Mohamed - Étudiant S5 BI
