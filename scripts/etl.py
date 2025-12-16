"""
ETL Northwind - Extract, Transform, Load
==========================================

Ce script extrait les données de la base Northwind Access,
les transforme en schéma dimensionnel (étoile), et les charge
dans des fichiers CSV pour l'analyse.

Auteur: Projet BI S5
Date: 2025-12-09
"""

import os
import sys
from datetime import datetime
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Configuration des chemins
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
PROCESSED_DIR = os.path.join(DATA_DIR, 'processed')
DB_PATH = os.path.join(BASE_DIR, 'Northwind 2012.accdb')

# Créer les répertoires nécessaires
os.makedirs(PROCESSED_DIR, exist_ok=True)

print("=" * 80)
print("ETL NORTHWIND - EXTRACTION, TRANSFORMATION, CHARGEMENT")
print("=" * 80)
print(f"Repertoire de base: {BASE_DIR}")
print(f"Repertoire de sortie: {PROCESSED_DIR}")
print(f"Base de données: {DB_PATH}")
print("=" * 80)



# Configuration SQL Server
SQL_SERVER = r'.\SQLEXPRESS'
SQL_DB = 'Northwind'

from db_utils import get_db_connection




def extract_data(conn):
    """
    EXTRACTION: Lit toutes les tables depuis Access
    """
    print("\n" + "=" * 80)
    print(" ETAPE 1: EXTRACTION DES DONNEES")
    print("=" * 80)
    
    tables = {
        'employees': 'SELECT * FROM Employees',
        'categories': 'SELECT * FROM Categories',
        'customers': 'SELECT * FROM Customers',
        'suppliers': 'SELECT * FROM Suppliers',
        'products': 'SELECT * FROM Products',
        'shippers': 'SELECT * FROM Shippers',
        'orders': 'SELECT * FROM Orders',
        'order_details': 'SELECT * FROM [Order Details]'
    }
    
    data = {}
    
    for table_name, query in tables.items():
        try:
            print(f"   Extraction: {table_name}...", end=" ")
            df = pd.read_sql(query, conn)
            data[table_name] = df
            print(f" [OK] {len(df):,} lignes")
        except Exception as e:
            print(f" [X] Erreur: {e}")
            data[table_name] = pd.DataFrame()
    
    print(f"\n [OK] {len(data)} tables extraites")
    return data


def transform_data(data):
    """
    TRANSFORMATION: Crée le schéma dimensionnel (étoile)
    """
    print("\n" + "=" * 80)
    print(" ETAPE 2: TRANSFORMATION DES DONNEES")
    print("=" * 80)
    
    transformed = {}
    
    # ========== DIMENSION: DimCustomers ==========
    print("\n   Creation de DimCustomers...")
    dim_customers = data['customers'].copy()
    dim_customers = dim_customers[[
        'CustomerID', 'CompanyName', 'ContactName', 'ContactTitle',
        'City', 'Region', 'Country', 'Phone'
    ]]
    dim_customers['Region'] = dim_customers['Region'].fillna('N/A')
    transformed['dim_customers'] = dim_customers
    print(f"      [OK] {len(dim_customers):,} clients")
    
    # ========== DIMENSION: DimProducts ==========
    print("   Creation de DimProducts...")
    dim_products = pd.merge(
        data['products'],
        data['categories'][['CategoryID', 'CategoryName']],
        on='CategoryID',
        how='left'
    )
    dim_products = pd.merge(
        dim_products,
        data['suppliers'][['SupplierID', 'CompanyName']].rename(
            columns={'CompanyName': 'SupplierName'}
        ),
        on='SupplierID',
        how='left'
    )
    dim_products = dim_products[[
        'ProductID', 'ProductName', 'CategoryName', 'SupplierName',
        'QuantityPerUnit', 'UnitPrice', 'UnitsInStock', 'Discontinued'
    ]]
    transformed['dim_products'] = dim_products
    print(f"      [OK] {len(dim_products):,} produits")
    
    # ========== DIMENSION: DimEmployees ==========
    print("   Creation de DimEmployees...")
    dim_employees = data['employees'].copy()
    dim_employees['FullName'] = (
        dim_employees['FirstName'] + ' ' + dim_employees['LastName']
    )
    dim_employees = dim_employees[[
        'EmployeeID', 'FullName', 'Title', 'City', 'Country', 'HireDate'
    ]]
    transformed['dim_employees'] = dim_employees
    print(f"      [OK] {len(dim_employees):,} employes")
    
    # ========== DIMENSION: DimShippers ==========
    print("   Creation de DimShippers...")
    dim_shippers = data['shippers'].copy()
    transformed['dim_shippers'] = dim_shippers
    print(f"      [OK] {len(dim_shippers):,} transporteurs")
    
    # ========== DIMENSION: DimTime ==========
    print("   Creation de DimTime...")
    orders_dates = pd.to_datetime(data['orders']['OrderDate'], errors='coerce')
    unique_dates = orders_dates.dropna().unique()
    
    dim_time = pd.DataFrame({
        'Date': pd.to_datetime(unique_dates)
    })
    dim_time['DateKey'] = dim_time['Date'].dt.strftime('%Y%m%d').astype(int)
    dim_time['Year'] = dim_time['Date'].dt.year
    dim_time['Quarter'] = dim_time['Date'].dt.quarter
    dim_time['Month'] = dim_time['Date'].dt.month
    dim_time['MonthName'] = dim_time['Date'].dt.strftime('%B')
    dim_time['Week'] = dim_time['Date'].dt.isocalendar().week
    dim_time['DayOfWeek'] = dim_time['Date'].dt.dayofweek
    dim_time['DayName'] = dim_time['Date'].dt.strftime('%A')
    
    dim_time = dim_time.sort_values('Date').reset_index(drop=True)
    transformed['dim_time'] = dim_time
    print(f"      [OK] {len(dim_time):,} dates uniques")
    
    # ========== FAIT: FactSales ==========
    print("   Creation de FactSales...")
    fact_sales = pd.merge(
        data['order_details'],
        data['orders'][['OrderID', 'CustomerID', 'EmployeeID', 'OrderDate', 'ShipVia']],
        on='OrderID',
        how='left'
    )
    
    # Calculer le montant total
    fact_sales['TotalAmount'] = (
        fact_sales['UnitPrice'] * 
        fact_sales['Quantity'] * 
        (1 - fact_sales['Discount'])
    )
    
    # Créer la clé de date
    fact_sales['OrderDate'] = pd.to_datetime(fact_sales['OrderDate'], errors='coerce')
    fact_sales['DateKey'] = fact_sales['OrderDate'].dt.strftime('%Y%m%d')
    fact_sales['DateKey'] = pd.to_numeric(fact_sales['DateKey'], errors='coerce')
    
    # Sélectionner les colonnes finales
    fact_sales = fact_sales[[
        'OrderID', 'ProductID', 'CustomerID', 'EmployeeID', 'DateKey',
        'ShipVia', 'Quantity', 'UnitPrice', 'Discount', 'TotalAmount'
    ]].rename(columns={'ShipVia': 'ShipperID'})
    
    # Nettoyer les valeurs nulles
    fact_sales = fact_sales.dropna(subset=['DateKey'])
    
    transformed['fact_sales'] = fact_sales
    print(f"      [OK] {len(fact_sales):,} lignes de vente")
    
    print("\n [OK] Transformation terminee")
    return transformed


def load_data(transformed):
    """
    CHARGEMENT: Sauvegarde les données transformées en CSV
    """
    print("\n" + "=" * 80)
    print(" ETAPE 3: CHARGEMENT DES DONNEES")
    print("=" * 80)
    
    files_created = []
    
    for name, df in transformed.items():
        try:
            filepath = os.path.join(PROCESSED_DIR, f'{name}.csv')
            df.to_csv(filepath, index=False, encoding='utf-8-sig')
            size_mb = os.path.getsize(filepath) / (1024 * 1024)
            print(f"   [OK] {name}.csv -> {len(df):,} lignes ({size_mb:.2f} MB)")
            files_created.append(filepath)
        except Exception as e:
            print(f"   [X] Erreur lors de la sauvegarde de {name}: {e}")
    
    print(f"\n [OK] {len(files_created)} fichiers crees dans {PROCESSED_DIR}")
    return files_created


def generate_summary_report(data, transformed):
    """
    Génère un rapport récapitulatif de l'ETL
    """
    print("\n" + "=" * 80)
    print(" GENERATION DU RAPPORT RECAPITULATIF")
    print("=" * 80)
    
    report_path = os.path.join(DATA_DIR, 'etl_report.txt')
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("RAPPORT ETL NORTHWIND\n")
        f.write("=" * 80 + "\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Base de données source: {DB_PATH}\n\n")
        
        f.write("DONNÉES EXTRAITES:\n")
        f.write("-" * 80 + "\n")
        for name, df in data.items():
            f.write(f"  - {name.upper():20} : {len(df):>6,} lignes\n")
        
        f.write("\n")
        f.write("DONNÉES TRANSFORMÉES (SCHÉMA DIMENSIONNEL):\n")
        f.write("-" * 80 + "\n")
        for name, df in transformed.items():
            f.write(f"  - {name.upper():20} : {len(df):>6,} lignes\n")
        
        if 'fact_sales' in transformed:
            fact = transformed['fact_sales']
            total_revenue = fact['TotalAmount'].sum()
            avg_order = fact.groupby('OrderID')['TotalAmount'].sum().mean()
            
            f.write("\n")
            f.write("STATISTIQUES CLÉS:\n")
            f.write("-" * 80 + "\n")
            f.write(f"  - Chiffre d'affaires total  : ${total_revenue:,.2f}\n")
            f.write(f"  - Nombre de commandes       : {fact['OrderID'].nunique():,}\n")
            f.write(f"  - Panier moyen              : ${avg_order:,.2f}\n")
            f.write(f"  - Nombre de produits vendus : {fact['ProductID'].nunique():,}\n")
            f.write(f"  - Nombre de clients         : {fact['CustomerID'].nunique():,}\n")
        
        f.write("\n")
        f.write("=" * 80 + "\n")
        f.write("ETL TERMINÉ AVEC SUCCÈS\n")
        f.write("=" * 80 + "\n")
    
    print(f"   [OK] Rapport sauvegarde: {report_path}")


def main():
    """
    Fonction principale qui orchestre l'ETL
    """
    start_time = datetime.now()
    

    # Connexion
    # Connexion
    conn = get_db_connection(server=SQL_SERVER, database=SQL_DB)
    if conn is None:
        print("\n [X] ETL interrompu: impossible de se connecter a la base de donnees SQL Server")
        print("\n Pour executer ce script, assurez-vous que:")
        print("   1. Python est installe")
        print("   2. pyodbc est installe: pip install pyodbc")
        print("   3. SQL Server Express est lance et la base 'Northwind' existe")
        return

    
    try:
        # Extraction
        data = extract_data(conn)
        
        # Transformation
        transformed = transform_data(data)
        
        # Chargement
        files_created = load_data(transformed)
        
        # Rapport
        generate_summary_report(data, transformed)
        
        # Résumé final
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        print("\n" + "=" * 80)
        print(" ETL TERMINE AVEC SUCCES")
        print("=" * 80)
        print(f" Duree: {duration:.2f} secondes")
        print(f" Fichiers crees: {len(files_created)}")
        print(f" Repertoire: {PROCESSED_DIR}")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n [X] Erreur lors de l'ETL: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        conn.close()
        print("\n Connexion fermee")


if __name__ == "__main__":
    main()
