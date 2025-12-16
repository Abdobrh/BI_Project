# Analyse de la base de données Northwind
# Script pour extraire la structure et les statistiques des données

import os
import sys

# Ensure script can import db_utils
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from db_utils import get_db_connection

def analyze_access_db():
    """Analyse la base de données Access Northwind"""
    try:
        import pyodbc
        
        # Chemin vers la base Access
        db_path = r"c:\mon etude\s5-education\BI\BI_Project\Northwind 2012.accdb"
        
        if not os.path.exists(db_path):
            print(f"[X] Fichier non trouve: {db_path}")
            return
        
        # Connexion à la base Access
        conn_str = (
            r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
            f'DBQ={db_path};'
        )
        
        print("Analysis de la base Northwind Access...")
        print("=" * 60)
        
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        
        # Récupérer la liste des tables
        tables = []
        for table_info in cursor.tables(tableType='TABLE'):
            table_name = table_info.table_name
            if not table_name.startswith('MSys'):  # Ignorer les tables système
                tables.append(table_name)
        
        print(f"\n[OK] {len(tables)} tables trouvees:\n")
        
        # Analyser chaque table
        results = []
        for table in sorted(tables):
            try:
                # Compter les enregistrements
                cursor.execute(f"SELECT COUNT(*) FROM [{table}]")
                count = cursor.fetchone()[0]
                
                # Récupérer les colonnes
                cursor.execute(f"SELECT * FROM [{table}] WHERE 1=0")
                columns = [desc[0] for desc in cursor.description]
                
                results.append({
                    'table': table,
                    'rows': count,
                    'columns': len(columns),
                    'column_names': columns
                })
                
                print(f"  [TABLE] {table:30} -> {count:6} lignes, {len(columns):2} colonnes")
                
            except Exception as e:
                print(f"  [WARN]  {table:30} -> Erreur: {str(e)}")
        
        conn.close()
        
        # Sauvegarder le rapport
        report_path = r"c:\mon etude\s5-education\BI\BI_Project\data\data_analysis_report.txt"
        os.makedirs(os.path.dirname(report_path), exist_ok=True)
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("RAPPORT D'ANALYSE - BASE DE DONNEES NORTHWIND\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"Source: Northwind 2012.accdb\n")
            f.write(f"Nombre de tables: {len(results)}\n\n")
            
            for result in results:
                f.write(f"\n{'=' * 80}\n")
                f.write(f"Table: {result['table']}\n")
                f.write(f"{'=' * 80}\n")
                f.write(f"  Nombre d'enregistrements: {result['rows']}\n")
                f.write(f"  Nombre de colonnes: {result['columns']}\n")
                f.write(f"  Colonnes: {', '.join(result['column_names'])}\n")
        
        print(f"\n[OK] Rapport sauvegarde: {report_path}")
        print("\n" + "=" * 60)
        print("RESUME:")
        print(f"   - Total tables: {len(results)}")
        print(f"   - Total enregistrements: {sum(r['rows'] for r in results)}")
        
        return results
        
    except ImportError:
        print("\n[WARN]  Module 'pyodbc' non installe.")
        print("   Pour installer: pip install pyodbc")
        return None
    except Exception as e:
        print(f"\n[X] Erreur: {str(e)}")
        return None


def analyze_sql_server():
    """Analyse la base de données SQL Server Northwind"""
    print("\n" + "=" * 60)
    print("Analyse de la base SQL Server Northwind...")
    print("=" * 60)
    
    conn = get_db_connection()
    if not conn:
        print("[X] Impossible de se connecter a SQL Server.")
        return None
        
    cursor = conn.cursor()
    
    # Récupérer la liste des tables
    tables = []
    try:
        cursor.execute("SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_TYPE = 'BASE TABLE'")
        tables = [row[0] for row in cursor.fetchall()]
    except Exception as e:
        print(f"[X] Erreur lors de la recuperation des tables: {e}")
        conn.close()
        return None

    print(f"\n[OK] {len(tables)} tables trouvees dans SQL Server:\n")
    
    results = []
    for table in sorted(tables):
        try:
            # Compter les enregistrements
            cursor.execute(f"SELECT COUNT(*) FROM [{table}]")
            count = cursor.fetchone()[0]
            
            # Récupérer les colonnes
            cursor.columns(table=table)
            columns = [row.column_name for row in cursor.fetchall()]
            
            results.append({
                'table': table,
                'rows': count,
                'columns': len(columns),
                'column_names': columns
            })
            
            print(f"  [TABLE] {table:30} -> {count:6} lignes, {len(columns):2} colonnes")
            
        except Exception as e:
            print(f"  [WARN]  {table:30} -> Erreur: {str(e)}")
            
    conn.close()
    return results


if __name__ == "__main__":
    print("\n" + "[SEARCH]" * 30)
    print("   ANALYSE DES SOURCES DE DONNEES NORTHWIND")
    print("[SEARCH]" * 30 + "\n")
    
    # Analyser le SQL Server
    sql_results = analyze_sql_server()
    
    # Analyser Access
    access_results = analyze_access_db()
    
    print("\n" + "[OK]" * 30)
    print("   ANALYSE TERMINEE")
    print("[OK]" * 30 + "\n")
