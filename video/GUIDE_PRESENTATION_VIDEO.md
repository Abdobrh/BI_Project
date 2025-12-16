# Guide de Présentation Vidéo - Projet BI Northwind

**Durée recommandée:** 10-15 minutes  
**Format:** Capture d'écran + Voix

---

## STRUCTURE DE LA VIDÉO

### 🎬 INTRODUCTION (1-2 min)

**À l'écran:** Titre du projet + votre nom

**À dire:**
> "Bonjour, je suis [Votre Nom], étudiant en Business Intelligence S5. Je vais vous présenter mon projet BI complet basé sur la base de données Northwind. Ce projet couvre l'ensemble du pipeline BI : de l'extraction des données jusqu'aux tableaux de bord interactifs."

**Montrer brièvement:**
- Structure du projet (arborescence de fichiers)
- Technologies utilisées (Python, pandas, Plotly, Dash)

---

### 📊 PARTIE 1: ANALYSE DES DONNÉES (2 min)

**À l'écran:** Fichier `data/SCHEMA_ANALYSIS.md` ouvert

**À dire:**
> "J'ai commencé par analyser le schéma de la base Northwind qui contient 13 tables. Les 8 tables principales représentent les ventes, produits, clients, employés..."

**Montrer:**
- Le diagramme ou la liste des tables
- Les relations entre tables

**À dire:**
> "J'ai conçu un modèle dimensionnel en schéma étoile avec une table de faits (FactSales) et 5 dimensions : Clients, Produits, Employés, Temps, et Transporteurs."

---

### 🔄 PARTIE 2: PROCESSUS ETL (3 min)

**À l'écran:** Script `scripts/etl.py` ouvert

**À dire:**
> "Le cœur du projet est le processus ETL implémenté en Python. Il se décompose en 3 phases..."

**1. Extraction (30 sec)**
- Montrer la fonction `extract_data()`
- Expliquer: "J'utilise pyodbc pour me connecter à la base Access et pandas pour charger les données."

**2. Transformation (1 min)**
- Montrer la fonction `transform_data()`
- Expliquer: "Je crée les dimensions en enrichissant les données. Par exemple, DimProducts contient le nom de catégorie et le fournisseur grâce à des jointures."
- Montrer le calcul de TotalAmount: `Quantity × UnitPrice × (1 - Discount)`

**3. Chargement (30 sec)**
- Montrelez la fonction `load_data()`
- Expliquer: "Les données sont sauvegardées en CSV dans /data/processed/"

**Démonstration LIVE (1 min)**
```bash
python scripts/etl.py
```
- Laisser tourner quelques secondes
- Montrer les fichiers CSV créés
- Montrer le rapport etl_report.txt

---

### 📈 PARTIE 3: VISUALISATIONS STATIQUES (2 min)

**À l'écran:** Exécution de `generate_report_figures.py`

**À dire:**
> "Pour le rapport PDF, j'ai créé un script qui génère 9 graphiques professionnels en haute résolution."

**Exécuter:**
```bash
python scripts/generate_report_figures.py
```

**Montrer rapidement les graphiques générés:**
- CA par Catégorie
- Évolution mensuelle
- Top 10 produits
- Top 10 clients
- Performance employés
- Répartition géographique
- Dashboard récapitulatif

**À dire:**
> "Chaque graphique est généré en PNG 300 DPI et PDF pour une qualité publication."

---

### 💻 PARTIE 4: DASHBOARD INTERACTIF (3-4 min)

**À l'écran:** Lancement du dashboard

**Exécuter:**
```bash
python scripts/dashboard.py
```

**Attendre le démarrage, puis ouvrir:**
```
http://127.0.0.1:8050/
```

**Démonstration interactive:**

1. **KPIs (30 sec)**
   - Pointer les 4 indicateurs en haut
   - Expliquer chaque KPI

2. **Filtres (1 min)**
   - Montrer le filtre Catégorie: sélectionner "Beverages"
   - Observer la mise à jour en temps réel des graphiques
   - Montrer le filtre Pays: sélectionner "USA"
   - Observer à nouveau la mise à jour
   - Réinitialiser à "Tous"

3. **Graphiques (1-2 min)**
   - **Évolution mensuelle:** Survoler pour montrer les valeurs
   - **Catégories:** Expliquer la répartition
   - **Top Produits:** Montrer les produits star
   - **Top Clients:** Identifier les clients stratégiques
   - **Géographie:** Montrer la répartition par pays
   - **Employés:** Performance commerciale

**À dire:**
> "Ce dashboard est entièrement interactif. Les filtres permettent d'explorer les données de manière dynamique. Tous les graphiques se mettent à jour instantanément."

---

### 📓 PARTIE 5: NOTEBOOK JUPYTER (1-2 min)

**À l'écran:** Jupyter Notebook ouvert

**Montrer rapidement:**
- Cellule de chargement des données
- Calcul des KPIs
- 1-2 visualisations interactives Plotly
- Export Excel

**À dire:**
> "Le notebook Jupyter permet une analyse exploratoire interactive. Il inclut toutes les visualisations Plotly et génère automatiquement un rapport Excel."

---

### 🎯 CONCLUSION (1 min)

**À l'écran:** Retour sur la structure du projet ou README

**Résumer:**
> "En résumé, ce projet démontre un pipeline BI complet :
> - Analyse du schéma et modélisation dimensionnelle
> - ETL automatisé en Python
> - Visualisations statiques pour rapports
> - Dashboard web interactif
> - Documentation complète
> 
> Tous les scripts sont documentés et réutilisables. Le code est disponible sur GitHub/dépôt Git avec un README détaillé."

**Montrer brièvement:**
- README.md
- Structure des fichiers
- requirements.txt

**Terminer par:**
> "Merci de votre attention. Je reste disponible pour toute question."

---

## 📋 CHECKLIST AVANT ENREGISTREMENT

### Préparation Technique

- [ ] Fermer toutes les applications inutiles
- [ ] Augmenter la résolution d'écran (1920x1080 recommandé)
- [ ] Tester le micro (niveau audio)
- [ ] Préparer tous les fichiers à l'avance
- [ ] Exécuter l'ETL une fois pour avoir les données
- [ ] Tester le dashboard (qu'il démarre bien)
- [ ] Fermer notifications Windows

### Logiciels Nécessaires

- [ ] Logiciel de capture d'écran (OBS Studio, Camtasia, etc.)
- [ ] VS Code ou éditeur de code
- [ ] Terminal/PowerShell
- [ ] Navigateur web (pour dashboard)
- [ ] Jupyter Notebook

### Scénario

- [ ] Lire ce guide 2-3 fois
- [ ] Chronométrer chaque partie
- [ ] Préparer des notes (points clés seulement)
- [ ] S'entraîner 1-2 fois à blanc

---

## 💡 CONSEILS D'ENREGISTREMENT

### Voix
- Parler clairement et posément
- Faire des pauses entre les sections
- Sourire (on l'entend dans la voix!)
- Répéter si erreur mineure, on coupera au montage

### Écran
- Augmenter la taille de police (Ctrl + dans VS Code)
- Utiliser le mode plein écran
- Pointer avec le curseur les éléments importants
- Laisser quelques secondes pour que le spectateur lise

### Rythme
- Ne pas aller trop vite
- Laisser les graphiques s'afficher complètement
- Pauses de 2-3 secondes entre transitions

### Montage (si nécessaire)
- Couper les temps morts
- Accélérer légèrement les exécutions longues (1.5x)
- Ajouter un titre/générique de fin
- Vérifier le niveau audio

---

## 📁 FICHIERS À MENTIONNER

**Scripts principaux:**
- `scripts/etl.py` - ETL
- `scripts/dashboard.py` - Dashboard Dash
- `scripts/generate_report_figures.py` - Graphiques
- `notebooks/analyse_northwind.ipynb` - Analyse

**Documentation:**
- `README.md` - Guide utilisateur
- `INSTALLATION.md` - Guide installation
- `data/SCHEMA_ANALYSIS.md` - Analyse schéma
- `reports/RAPPORT_NORTHWIND_BI.md` - Rapport détaillé

**Données:**
- `Northwind 2012.accdb` - Source
- `data/processed/*.csv` - Données transformées

---

## ⏱️ TIMING RECOMMANDÉ

| Section | Durée | Cumulé |
|---------|-------|--------|
| Introduction | 1-2 min | 2 min |
| Analyse | 2 min | 4 min |
| ETL | 3 min | 7 min |
| Visualisations | 2 min | 9 min |
| Dashboard | 3-4 min | 13 min |
| Notebook | 1-2 min | 15 min |
| Conclusion | 1 min | 16 min |

**Total:** 15-16 minutes (idéal)

---

**Bonne chance pour la vidéo ! 🎬**
