"""
Dashboard Northwind - Application Dash Interactive
===================================================

Dashboard interactif pour l'analyse des données Northwind.
Utilise Plotly Dash pour créer une interface web interactive.

Auteur: Projet BI S5
Date: 2025-12-09
"""

import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from dash import Dash, html, dcc, Input, Output, callback
import warnings
warnings.filterwarnings('ignore')

# Chemins
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed')

# Charger les données
print("📊 Chargement des données...")

try:
    fact_sales = pd.read_csv(os.path.join(DATA_PATH, 'fact_sales.csv'))
    dim_customers = pd.read_csv(os.path.join(DATA_PATH, 'dim_customers.csv'))
    dim_products = pd.read_csv(os.path.join(DATA_PATH, 'dim_products.csv'))
    dim_employees = pd.read_csv(os.path.join(DATA_PATH, 'dim_employees.csv'))
    dim_time = pd.read_csv(os.path.join(DATA_PATH, 'dim_time.csv'))
    dim_shippers = pd.read_csv(os.path.join(DATA_PATH, 'dim_shippers.csv'))
    
    print("✅ Données chargées avec succès")
    
    # Préparer les données enrichies
    sales_enhanced = fact_sales.merge(
        dim_products[['ProductID', 'ProductName', 'CategoryName']], 
        on='ProductID', how='left'
    ).merge(
        dim_customers[['CustomerID', 'CompanyName', 'Country', 'City']], 
        on='CustomerID', how='left'
    ).merge(
        dim_employees[['EmployeeID', 'FullName']], 
        on='EmployeeID', how='left'
    ).merge(
        dim_time[['DateKey', 'Date', 'Year', 'Month', 'MonthName']], 
        on='DateKey', how='left'
    )
    
    sales_enhanced['Date'] = pd.to_datetime(sales_enhanced['Date'])
    
except FileNotFoundError as e:
    print(f"❌ Erreur: {e}")
    print("\n💡 Exécutez d'abord: python scripts/etl.py")
    exit(1)

# Couleurs du thème
COLORS = {
    'primary': '#1f77b4',
    'secondary': '#ff7f0e',
    'success': '#2ca02c',
    'danger': '#d62728',
    'background': '#f8f9fa',
    'text': '#212529'
}

# Initialiser l'application Dash
app = Dash(__name__, suppress_callback_exceptions=True)
app.title = "Dashboard Northwind BI"

# Layout de l'application
app.layout = html.Div([
    # En-tête
    html.Div([
        html.H1("📊 Tableau de Bord Northwind BI", 
                style={'textAlign': 'center', 'color': COLORS['primary'], 'marginBottom': 10}),
        html.P("Solution complète d'analyse de données - Base Northwind", 
               style={'textAlign': 'center', 'color': COLORS['text'], 'fontSize': 18})
    ], style={'padding': '20px', 'backgroundColor': COLORS['background']}),
    
    # KPIs principaux
    html.Div([
        html.H2("💰 Indicateurs Clés", style={'textAlign': 'center', 'marginBottom': 20}),
        html.Div([
            # KPI 1: CA Total
            html.Div([
                html.Div([
                    html.H3(f"${fact_sales['TotalAmount'].sum():,.2f}", 
                           style={'color': COLORS['success'], 'marginBottom': 5}),
                    html.P("Chiffre d'Affaires Total", style={'fontSize': 14})
                ], style={'textAlign': 'center', 'padding': '20px', 'backgroundColor': 'white', 
                         'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
            ], style={'width': '23%', 'display': 'inline-block', 'margin': '1%'}),
            
            # KPI 2: Nb Commandes
            html.Div([
                html.Div([
                    html.H3(f"{fact_sales['OrderID'].nunique():,}", 
                           style={'color': COLORS['primary'], 'marginBottom': 5}),
                    html.P("Commandes", style={'fontSize': 14})
                ], style={'textAlign': 'center', 'padding': '20px', 'backgroundColor': 'white', 
                         'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
            ], style={'width': '23%', 'display': 'inline-block', 'margin': '1%'}),
            
            # KPI 3: Panier moyen
            html.Div([
                html.Div([
                    html.H3(f"${fact_sales.groupby('OrderID')['TotalAmount'].sum().mean():,.2f}", 
                           style={'color': COLORS['secondary'], 'marginBottom': 5}),
                    html.P("Panier Moyen", style={'fontSize': 14})
                ], style={'textAlign': 'center', 'padding': '20px', 'backgroundColor': 'white', 
                         'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
            ], style={'width': '23%', 'display': 'inline-block', 'margin': '1%'}),
            
            # KPI 4: Taux remise
            html.Div([
                html.Div([
                    html.H3(f"{fact_sales['Discount'].mean():.1%}", 
                           style={'color': COLORS['danger'], 'marginBottom': 5}),
                    html.P("Taux de Remise Moyen", style={'fontSize': 14})
                ], style={'textAlign': 'center', 'padding': '20px', 'backgroundColor': 'white', 
                         'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
            ], style={'width': '23%', 'display': 'inline-block', 'margin': '1%'})
        ])
    ], style={'padding': '20px'}),
    
    # Filtres
    html.Div([
        html.H3("🔍 Filtres", style={'marginBottom': 15}),
        html.Div([
            html.Div([
                html.Label("Catégorie:"),
                dcc.Dropdown(
                    id='category-filter',
                    options=[{'label': 'Toutes', 'value': 'ALL'}] + 
                            [{'label': cat, 'value': cat} for cat in sales_enhanced['CategoryName'].dropna().unique()],
                    value='ALL',
                    style={'width': '100%'}
                )
            ], style={'width': '30%', 'display': 'inline-block', 'marginRight': '3%'}),
            
            html.Div([
                html.Label("Pays:"),
                dcc.Dropdown(
                    id='country-filter',
                    options=[{'label': 'Tous', 'value': 'ALL'}] + 
                            [{'label': country, 'value': country} for country in sales_enhanced['Country'].dropna().unique()],
                    value='ALL',
                    style={'width': '100%'}
                )
            ], style={'width': '30%', 'display': 'inline-block', 'marginRight': '3%'}),
            
            html.Div([
                html.Label("Année:"),
                dcc.Dropdown(
                    id='year-filter',
                    options=[{'label': 'Toutes', 'value': 'ALL'}] + 
                            [{'label': str(year), 'value': year} for year in sorted(sales_enhanced['Year'].dropna().unique())],
                    value='ALL',
                    style={'width': '100%'}
                )
            ], style={'width': '30%', 'display': 'inline-block'})
        ])
    ], style={'padding': '20px', 'backgroundColor': 'white', 'margin': '20px', 
             'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    
    # Graphiques
    html.Div([
        # Ligne 1: Évolution + Catégories
        html.Div([
            html.Div([
                dcc.Graph(id='evolution-chart')
            ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '2%'}),
            
            html.Div([
                dcc.Graph(id='category-chart')
            ], style={'width': '48%', 'display': 'inline-block'})
        ]),
        
        # Ligne 2: Top Produits + Top Clients
        html.Div([
            html.Div([
                dcc.Graph(id='products-chart')
            ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '2%'}),
            
            html.Div([
                dcc.Graph(id='customers-chart')
            ], style={'width': '48%', 'display': 'inline-block'})
        ]),
        
        # Ligne 3: Carte géographique + Performance employés
        html.Div([
            html.Div([
                dcc.Graph(id='geo-chart')
            ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '2%'}),
            
            html.Div([
                dcc.Graph(id='employees-chart')
            ], style={'width': '48%', 'display': 'inline-block'})
        ])
    ], style={'padding': '20px'})
], style={'backgroundColor': COLORS['background']})


# Callbacks pour l'interactivité
@app.callback(
    [Output('evolution-chart', 'figure'),
     Output('category-chart', 'figure'),
     Output('products-chart', 'figure'),
     Output('customers-chart', 'figure'),
     Output('geo-chart', 'figure'),
     Output('employees-chart', 'figure')],
    [Input('category-filter', 'value'),
     Input('country-filter', 'value'),
     Input('year-filter', 'value')]
)
def update_charts(category, country, year):
    # Filtrer les données
    filtered = sales_enhanced.copy()
    
    if category != 'ALL':
        filtered = filtered[filtered['CategoryName'] == category]
    if country != 'ALL':
        filtered = filtered[filtered['Country'] == country]
    if year != 'ALL':
        filtered = filtered[filtered['Year'] == year]
    
    # 1. Évolution temporelle
    monthly = filtered.groupby(filtered['Date'].dt.to_period('M'))['TotalAmount'].sum()
    monthly.index = monthly.index.to_timestamp()
    
    evolution_fig = px.line(
        x=monthly.index, y=monthly.values,
        title='📈 Évolution Mensuelle du CA',
        labels={'x': 'Mois', 'y': 'Chiffre d\'Affaires ($)'}
    )
    evolution_fig.update_traces(line_color=COLORS['primary'], line_width=3)
    evolution_fig.update_layout(hovermode='x unified')
    
    # 2. Ventes par catégorie
    category_sales = filtered.groupby('CategoryName')['TotalAmount'].sum().sort_values(ascending=True)
    
    category_fig = px.bar(
        x=category_sales.values, y=category_sales.index,
        title='📦 CA par Catégorie',
        labels={'x': 'Chiffre d\'Affaires ($)', 'y': 'Catégorie'},
        orientation='h',
        color=category_sales.values,
        color_continuous_scale='Blues'
    )
    category_fig.update_layout(showlegend=False)
    
    # 3. Top 10 produits
    top_products = filtered.groupby('ProductName')['TotalAmount'].sum().sort_values(ascending=False).head(10)
    
    products_fig = px.bar(
        x=top_products.values, y=top_products.index,
        title='🏆 Top 10 Produits',
        labels={'x': 'CA ($)', 'y': 'Produit'},
        orientation='h',
        color=top_products.values,
        color_continuous_scale='Greens'
    )
    products_fig.update_layout(showlegend=False, yaxis={'categoryorder': 'total ascending'})
    
    # 4. Top 10 clients
    top_customers = filtered.groupby('CompanyName')['TotalAmount'].sum().sort_values(ascending=False).head(10)
    
    customers_fig = px.bar(
        x=top_customers.values, y=top_customers.index,
        title='👥 Top 10 Clients',
        labels={'x': 'CA ($)', 'y': 'Client'},
        orientation='h',
        color=top_customers.values,
        color_continuous_scale='Oranges'
    )
    customers_fig.update_layout(showlegend=False, yaxis={'categoryorder': 'total ascending'})
    
    # 5. Répartition géographique
    geo_sales = filtered.groupby('Country')['TotalAmount'].sum().sort_values(ascending=False)
    
    geo_fig = px.pie(
        values=geo_sales.values, names=geo_sales.index,
        title='🌍 Répartition Géographique du CA',
        hole=0.4
    )
    geo_fig.update_traces(textposition='inside', textinfo='percent+label')
    
    # 6. Performance employés
    employee_sales = filtered.groupby('FullName')['TotalAmount'].sum().sort_values(ascending=True)
    
    employees_fig = px.bar(
        x=employee_sales.values, y=employee_sales.index,
        title='💼 Performance des Employés',
        labels={'x': 'CA ($)', 'y': 'Employé'},
        orientation='h',
        color=employee_sales.values,
        color_continuous_scale='Purples'
    )
    employees_fig.update_layout(showlegend=False)
    
    return evolution_fig, category_fig, products_fig, customers_fig, geo_fig, employees_fig


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🚀 Lancement du Dashboard Northwind BI")
    print("=" * 60)
    print("\n📍 URL: http://127.0.0.1:8050/")
    print("\n💡 Appuyez sur Ctrl+C pour arrêter le serveur\n")
    
    app.run_server(debug=True, port=8050)
