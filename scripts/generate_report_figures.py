"""
Generation de Graphiques pour le Rapport PDF
============================================

Ce script genere des visualisations statiques (PNG/PDF) 
pour inclure dans le rapport final.

Auteur: Projet BI S5
Date: 2025-12-09
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed')
FIGURES_PATH = os.path.join(BASE_DIR, 'figures')
os.makedirs(FIGURES_PATH, exist_ok=True)

# Style matplotlib
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 7)
plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

print("=" * 80)
print("GENERATION DES VISUALISATIONS POUR LE RAPPORT")
print("=" * 80)

# Charger les données
print("\nChargement des donnees...")
try:
    fact_sales = pd.read_csv(os.path.join(DATA_PATH, 'fact_sales.csv'))
    dim_customers = pd.read_csv(os.path.join(DATA_PATH, 'dim_customers.csv'))
    dim_products = pd.read_csv(os.path.join(DATA_PATH, 'dim_products.csv'))
    dim_employees = pd.read_csv(os.path.join(DATA_PATH, 'dim_employees.csv'))
    dim_time = pd.read_csv(os.path.join(DATA_PATH, 'dim_time.csv'))
    print("[OK] Donnees chargees")
except FileNotFoundError as e:
    print(f"[X] Erreur de chargement: {e}")
    exit(1)

# Préparer les données enrichies
sales_enhanced = fact_sales.merge(
    dim_products[['ProductID', 'ProductName', 'CategoryName']], 
    on='ProductID', how='left'
).merge(
    dim_customers[['CustomerID', 'CompanyName', 'Country']], 
    on='CustomerID', how='left'
).merge(
    dim_employees[['EmployeeID', 'FullName', 'Title']], 
    on='EmployeeID', how='left'
).merge(
    dim_time[['DateKey', 'Date', 'Year', 'Month']], 
    on='DateKey', how='left'
)

sales_enhanced['Date'] = pd.to_datetime(sales_enhanced['Date'])


def save_figure(fig, filename, dpi=300):
    """Sauvegarde une figure en PNG et PDF"""
    filepath_png = os.path.join(FIGURES_PATH, f'{filename}.png')
    filepath_pdf = os.path.join(FIGURES_PATH, f'{filename}.pdf')
    
    fig.savefig(filepath_png, dpi=dpi, bbox_inches='tight', facecolor='white')
    fig.savefig(filepath_pdf, bbox_inches='tight', facecolor='white')
    
    print(f"  [OK] {filename}.png + .pdf")
    plt.close(fig)


# ========== GRAPHIQUE 1: CA par Catégorie ==========
print("\nGeneration du graphique 1: CA par Categorie...")
category_sales = sales_enhanced.groupby('CategoryName')['TotalAmount'].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(category_sales.index, category_sales.values, color=sns.color_palette("Blues_r", len(category_sales)))

ax.set_xlabel('Chiffre d\'Affaires ($)', fontweight='bold')
ax.set_ylabel('Categorie', fontweight='bold')
ax.set_title('Chiffre d\'Affaires par Categorie de Produits', fontsize=16, fontweight='bold', pad=20)

# Ajouter les valeurs sur les barres
for i, (cat, val) in enumerate(category_sales.items()):
    ax.text(val, i, f' ${val:,.0f}', va='center', fontweight='bold')

ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
save_figure(fig, '01_ca_par_categorie')


# ========== GRAPHIQUE 2: Évolution Temporelle ==========
print("Generation du graphique 2: Evolution Mensuelle...")
monthly_sales = sales_enhanced.groupby(sales_enhanced['Date'].dt.to_period('M'))['TotalAmount'].sum()
monthly_sales.index = monthly_sales.index.to_timestamp()

fig, ax = plt.subplots(figsize=(14, 7))
ax.plot(monthly_sales.index, monthly_sales.values, marker='o', linewidth=2.5, 
        markersize=6, color='#1f77b4')

ax.fill_between(monthly_sales.index, monthly_sales.values, alpha=0.3, color='#1f77b4')

ax.set_xlabel('Mois', fontweight='bold')
ax.set_ylabel('Chiffre d\'Affaires ($)', fontweight='bold')
ax.set_title('Evolution Mensuelle du Chiffre d\'Affaires', fontsize=16, fontweight='bold', pad=20)

# Format des valeurs en y
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

ax.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
save_figure(fig, '02_evolution_mensuelle')


# ========== GRAPHIQUE 3: Top 10 Produits ==========
print("Generation du graphique 3: Top 10 Produits...")
top10_products = sales_enhanced.groupby('ProductName')['TotalAmount'].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots(figsize=(10, 7))
bars = ax.barh(range(len(top10_products)), top10_products.values, 
               color=sns.color_palette("Greens_r", 10))

ax.set_yticks(range(len(top10_products)))
ax.set_yticklabels(top10_products.index)
ax.set_xlabel('Chiffre d\'Affaires ($)', fontweight='bold')
ax.set_title('Top 10 Produits par Chiffre d\'Affaires', fontsize=16, fontweight='bold', pad=20)

# Ajouter les valeurs
for i, val in enumerate(top10_products.values):
    ax.text(val, i, f' ${val:,.0f}', va='center', fontweight='bold')

ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
save_figure(fig, '03_top10_produits')


# ========== GRAPHIQUE 4: Top 10 Clients ==========
print("Generation du graphique 4: Top 10 Clients...")
top10_customers = sales_enhanced.groupby('CompanyName')['TotalAmount'].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots(figsize=(10, 7))
bars = ax.barh(range(len(top10_customers)), top10_customers.values,
               color=sns.color_palette("Oranges_r", 10))

ax.set_yticks(range(len(top10_customers)))
ax.set_yticklabels(top10_customers.index)
ax.set_xlabel('Chiffre d\'Affaires ($)', fontweight='bold')
ax.set_title('Top 10 Clients par Chiffre d\'Affaires', fontsize=16, fontweight='bold', pad=20)

for i, val in enumerate(top10_customers.values):
    ax.text(val, i, f' ${val:,.0f}', va='center', fontweight='bold')

ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
save_figure(fig, '04_top10_clients')


# ========== GRAPHIQUE 5: Performance Employés ==========
print("Generation du graphique 5: Performance Employes...")
employee_sales = sales_enhanced.groupby('FullName')['TotalAmount'].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(range(len(employee_sales)), employee_sales.values,
              color=sns.color_palette("Purples_r", len(employee_sales)))

ax.set_xticks(range(len(employee_sales)))
ax.set_xticklabels(employee_sales.index, rotation=45, ha='right')
ax.set_ylabel('Chiffre d\'Affaires ($)', fontweight='bold')
ax.set_title('Performance Commerciale par Employe', fontsize=16, fontweight='bold', pad=20)

# Ajouter les valeurs sur les barres
for i, val in enumerate(employee_sales.values):
    ax.text(i, val, f'${val/1000:.0f}K', ha='center', va='bottom', fontweight='bold')

ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
save_figure(fig, '05_performance_employes')


# ========== GRAPHIQUE 6: Répartition Géographique ==========
print("Generation du graphique 6: Repartition Geographique...")
country_sales = sales_enhanced.groupby('Country')['TotalAmount'].sum().sort_values(ascending=False)

# Top 10 + Autres
top_countries = country_sales.head(10)
autres = country_sales[10:].sum()
if autres > 0:
    top_countries['Autres'] = autres

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# Pie chart
colors = sns.color_palette("Set3", len(top_countries))
wedges, texts, autotexts = ax1.pie(
    top_countries.values, 
    labels=top_countries.index,
    autopct='%1.1f%%',
    colors=colors,
    startangle=90,
    textprops={'fontweight': 'bold'}
)

ax1.set_title('Repartition du CA par Pays (Top 10)', fontsize=14, fontweight='bold', pad=20)

# Bar chart
ax2.barh(range(len(country_sales.head(15))), country_sales.head(15).values,
         color=sns.color_palette("viridis", 15))
ax2.set_yticks(range(len(country_sales.head(15))))
ax2.set_yticklabels(country_sales.head(15).index)
ax2.set_xlabel('Chiffre d\'Affaires ($)', fontweight='bold')
ax2.set_title('Top 15 Pays par CA', fontsize=14, fontweight='bold', pad=20)
ax2.grid(axis='x', alpha=0.3)

plt.tight_layout()
save_figure(fig, '06_repartition_geographique')


# ========== GRAPHIQUE 7: Matrice de Corrélation ==========
print("Generation du graphique 7: Analyse de Correlation...")

# Préparer les données pour la corrélation
corr_data = fact_sales[['Quantity', 'UnitPrice', 'Discount', 'TotalAmount']].copy()

fig, ax = plt.subplots(figsize=(10, 8))
correlation = corr_data.corr()

sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=1, cbar_kws={'label': 'Correlation'},
            ax=ax, vmin=-1, vmax=1)

ax.set_title('Matrice de Correlation des Metriques de Vente', 
            fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
save_figure(fig, '07_correlation_metriques')


# ========== GRAPHIQUE 8: Distribution des Quantités ==========
print("Generation du graphique 8: Distribution des Ventes...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Quantité
axes[0, 0].hist(fact_sales['Quantity'], bins=30, color='skyblue', edgecolor='black', alpha=0.7)
axes[0, 0].set_xlabel('Quantite par Ligne de Commande', fontweight='bold')
axes[0, 0].set_ylabel('Frequence', fontweight='bold')
axes[0, 0].set_title('Distribution des Quantites', fontweight='bold')
axes[0, 0].grid(alpha=0.3)

# Prix unitaire
axes[0, 1].hist(fact_sales['UnitPrice'], bins=30, color='lightcoral', edgecolor='black', alpha=0.7)
axes[0, 1].set_xlabel('Prix Unitaire ($)', fontweight='bold')
axes[0, 1].set_ylabel('Frequence', fontweight='bold')
axes[0, 1].set_title('Distribution des Prix Unitaires', fontweight='bold')
axes[0, 1].grid(alpha=0.3)

# Remise
axes[1, 0].hist(fact_sales['Discount'], bins=20, color='lightgreen', edgecolor='black', alpha=0.7)
axes[1, 0].set_xlabel('Taux de Remise', fontweight='bold')
axes[1, 0].set_ylabel('Frequence', fontweight='bold')
axes[1, 0].set_title('Distribution des Remises', fontweight='bold')
axes[1, 0].grid(alpha=0.3)

# Montant total
axes[1, 1].hist(fact_sales['TotalAmount'], bins=30, color='plum', edgecolor='black', alpha=0.7)
axes[1, 1].set_xlabel('Montant Total ($)', fontweight='bold')
axes[1, 1].set_ylabel('Frequence', fontweight='bold')
axes[1, 1].set_title('Distribution des Montants', fontweight='bold')
axes[1, 1].grid(alpha=0.3)

plt.suptitle('Distributions des Variables de Vente', fontsize=16, fontweight='bold', y=1.00)
plt.tight_layout()
save_figure(fig, '08_distributions_ventes')


# ========== GRAPHIQUE 9: Dashboard Récapitulatif ==========
print("Generation du graphique 9: Dashboard Recapitulatif...")

fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# KPIs en haut
ax_kpi = fig.add_subplot(gs[0, :])
ax_kpi.axis('off')

kpis = [
    ('CA Total', f'${fact_sales["TotalAmount"].sum():,.2f}', 'green'),
    ('Commandes', f'{fact_sales["OrderID"].nunique():,}', 'blue'),
    ('Panier Moyen', f'${fact_sales.groupby("OrderID")["TotalAmount"].sum().mean():,.2f}', 'orange'),
    ('Remise Moy.', f'{fact_sales["Discount"].mean():.1%}', 'red')
]

for i, (label, value, color) in enumerate(kpis):
    x = 0.125 + i * 0.25
    ax_kpi.text(x, 0.7, value, ha='center', va='top', fontsize=24, fontweight='bold', color=color)
    ax_kpi.text(x, 0.3, label, ha='center', va='top', fontsize=12, fontweight='bold')

# Catégories
ax1 = fig.add_subplot(gs[1, 0])
cat_sales = sales_enhanced.groupby('CategoryName')['TotalAmount'].sum().sort_values(ascending=False).head(5)
ax1.barh(range(len(cat_sales)), cat_sales.values, color='skyblue')
ax1.set_yticks(range(len(cat_sales)))
ax1.set_yticklabels(cat_sales.index, fontsize=9)
ax1.set_title('Top 5 Categories', fontweight='bold')
ax1.grid(axis='x', alpha=0.3)

# Produits
ax2 = fig.add_subplot(gs[1, 1])
prod_sales = sales_enhanced.groupby('ProductName')['TotalAmount'].sum().sort_values(ascending=False).head(5)
ax2.barh(range(len(prod_sales)), prod_sales.values, color='lightcoral')
ax2.set_yticks(range(len(prod_sales)))
ax2.set_yticklabels([p[:20] for p in prod_sales.index], fontsize=9)
ax2.set_title('Top 5 Produits', fontweight='bold')
ax2.grid(axis='x', alpha=0.3)

# Pays
ax3 = fig.add_subplot(gs[1, 2])
country_sales_top = sales_enhanced.groupby('Country')['TotalAmount'].sum().sort_values(ascending=False).head(5)
ax3.barh(range(len(country_sales_top)), country_sales_top.values, color='lightgreen')
ax3.set_yticks(range(len(country_sales_top)))
ax3.set_yticklabels(country_sales_top.index, fontsize=9)
ax3.set_title('Top 5 Pays', fontweight='bold')
ax3.grid(axis='x', alpha=0.3)

# Évolution (en bas, sur toute la largeur)
ax4 = fig.add_subplot(gs[2, :])
monthly = sales_enhanced.groupby(sales_enhanced['Date'].dt.to_period('M'))['TotalAmount'].sum()
monthly.index = monthly.index.to_timestamp()
ax4.plot(monthly.index, monthly.values, marker='o', linewidth=2, markersize=5, color='#1f77b4')
ax4.fill_between(monthly.index, monthly.values, alpha=0.3, color='#1f77b4')
ax4.set_xlabel('Mois', fontweight='bold')
ax4.set_ylabel('CA ($)', fontweight='bold')
ax4.set_title('Evolution Mensuelle', fontweight='bold')
ax4.grid(alpha=0.3)
plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45)

plt.suptitle('Dashboard Northwind BI - Vue d\'Ensemble', fontsize=18, fontweight='bold', y=0.98)
save_figure(fig, '09_dashboard_recapitulatif')


# Résumé
print("\n" + "=" * 80)
print("GENERATION TERMINEE")
print("=" * 80)
print(f"\n[OK] {len([f for f in os.listdir(FIGURES_PATH) if f.endswith('.png')])} graphiques generes dans: {FIGURES_PATH}")
print("\nFichiers crees:")
for f in sorted(os.listdir(FIGURES_PATH)):
    if f.endswith('.png'):
        print(f"  - {f}")
print("\n" + "=" * 80)
