"""
Script de test pour vérifier le générateur de graphiques interactif.
Ce script simule l'utilisation dans un notebook sans widgets.
"""

import pandas as pd
import sys
import os

# Ajouter le répertoire notebooks au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'notebooks'))

from visualization_utils import create_merged_datasets

print("=" * 80)
print("TEST DU GÉNÉRATEUR DE GRAPHIQUES INTERACTIF")
print("=" * 80)

# Charger les données
DATA_PATH = '../data/processed/'

try:
    print("\n1. Chargement des données...")
    fact_sales = pd.read_csv(DATA_PATH + 'fact_sales.csv')
    dim_customers = pd.read_csv(DATA_PATH + 'dim_customers.csv')
    dim_products = pd.read_csv(DATA_PATH + 'dim_products.csv')
    dim_employees = pd.read_csv(DATA_PATH + 'dim_employees.csv')
    dim_time = pd.read_csv(DATA_PATH + 'dim_time.csv')
    dim_shippers = pd.read_csv(DATA_PATH + 'dim_shippers.csv')
    
    print("   ✓ Toutes les données chargées avec succès")
    
    # Créer les datasets fusionnés
    print("\n2. Création des datasets fusionnés...")
    datasets = create_merged_datasets(
        fact_sales=fact_sales,
        dim_customers=dim_customers,
        dim_products=dim_products,
        dim_employees=dim_employees,
        dim_time=dim_time,
        dim_shippers=dim_shippers
    )
    
    print("   ✓ Datasets fusionnés créés avec succès")
    print("\n   Datasets disponibles:")
    for name, df in datasets.items():
        print(f"     - {name}: {len(df):,} lignes, {len(df.columns)} colonnes")
    
    # Vérifier les colonnes importantes
    print("\n3. Vérification des colonnes clés...")
    ventes_completes = datasets['Ventes Complètes']
    
    expected_columns = [
        'TotalAmount', 'Quantity', 'CategoryName', 'ProductName',
        'CompanyName', 'Country', 'FullName', 'Date', 'Year', 'Month'
    ]
    
    missing_columns = [col for col in expected_columns if col not in ventes_completes.columns]
    
    if missing_columns:
        print(f"   ⚠ Colonnes manquantes: {missing_columns}")
    else:
        print("   ✓ Toutes les colonnes clés sont présentes")
    
    # Afficher quelques statistiques
    print("\n4. Statistiques du dataset 'Ventes Complètes':")
    print(f"   - Période: {ventes_completes['Date'].min()} à {ventes_completes['Date'].max()}")
    print(f"   - CA total: ${ventes_completes['TotalAmount'].sum():,.2f}")
    print(f"   - Nombre de pays: {ventes_completes['Country'].nunique()}")
    print(f"   - Nombre de produits: {ventes_completes['ProductName'].nunique()}")
    print(f"   - Nombre de catégories: {ventes_completes['CategoryName'].nunique()}")
    
    print("\n" + "=" * 80)
    print("✓ TEST RÉUSSI - Le module est prêt à être utilisé dans le notebook!")
    print("=" * 80)
    print("\nPour utiliser l'interface interactive:")
    print("1. Ouvrir notebooks/analyse_northwind.ipynb")
    print("2. Exécuter toutes les cellules jusqu'à la section 7")
    print("3. Utiliser les widgets pour créer des graphiques personnalisés")
    
except FileNotFoundError as e:
    print(f"\nERREUR: Fichier introuvable - {e}")
    print("\nAssurez-vous d'avoir execute le script ETL d'abord:")
    print("   python scripts/etl.py")
    sys.exit(1)
    
except Exception as e:
    print(f"\nERREUR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
