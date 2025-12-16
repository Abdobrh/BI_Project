# Installation des dépendances Python pour le projet Northwind BI

## Commandes d'installation

### Option 1: Installation individuelle
```bash
pip install pyodbc
pip install pandas
pip install numpy
pip install matplotlib
pip install seaborn
pip install openpyxl
pip install plotly
pip install jupyter
```

### Option 2: Installation groupée (recommandé)
```bash
pip install -r requirements.txt
```

## Vérification de l'installation

```bash
python -c "import pandas, pyodbc, matplotlib, seaborn; print('✅ Tous les modules sont installés')"
```

## Exécution de l'ETL

Une fois les dépendances installées:

```bash
cd "c:/mon etude/s5-education/BI/BI_Project"
python scripts/etl.py
```

## Prérequis système

- **Python 3.8+** requis
- **Microsoft Access Driver** pour pyodbc:
  - Sur Windows: généralement déjà installé avec Office
  - Vérifier: Panneau de configuration → Outils d'administration → Sources de données ODBC
  
## Résolution de problèmes

### Erreur "Python not found"
- Installer Python depuis python.org ou Microsoft Store
- Ajouter Python au PATH

### Erreur "Microsoft Access Driver not found"
- Installer Microsoft Access Database Engine 2016 Redistributable
- Télécharger depuis le site Microsoft

### Erreur de dépendance
- Essayer: `pip install --upgrade pip`
- Puis réinstaller les packages
