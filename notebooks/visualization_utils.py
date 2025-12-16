"""
Module de génération interactive de graphiques pour l'analyse Northwind.

Ce module fournit une interface utilisateur interactive pour créer des visualisations
à partir des données du data warehouse Northwind sans écrire de code.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from ipywidgets import interact, widgets, Layout, VBox, HBox, Output
from IPython.display import display, clear_output
import warnings
warnings.filterwarnings('ignore')


class InteractiveGraphGenerator:
    """
    Générateur de graphiques interactifs pour les notebooks Jupyter.
    
    Cette classe crée une interface utilisateur avec des widgets permettant
    de sélectionner dynamiquement les données et le type de graphique à afficher.
    """
    
    def __init__(self, data_dict):
        """
        Initialise le générateur avec les données.
        
        Args:
            data_dict (dict): Dictionnaire contenant les DataFrames
                             Format: {'nom_dataset': dataframe, ...}
        """
        self.data_dict = data_dict
        self.current_df = None
        self.output = Output()
        
        # Styles pour les widgets
        self.style = {'description_width': '150px'}
        self.layout = Layout(width='300px')
        
    def _get_numeric_columns(self, df):
        """Retourne les colonnes numériques d'un DataFrame."""
        return df.select_dtypes(include=['number']).columns.tolist()
    
    def _get_categorical_columns(self, df):
        """Retourne les colonnes catégorielles d'un DataFrame."""
        return df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    def _get_datetime_columns(self, df):
        """Retourne les colonnes datetime d'un DataFrame."""
        datetime_cols = df.select_dtypes(include=['datetime64']).columns.tolist()
        # Vérifier aussi les colonnes qui pourraient être converties en datetime
        for col in df.columns:
            if 'date' in col.lower() and col not in datetime_cols:
                try:
                    pd.to_datetime(df[col])
                    datetime_cols.append(col)
                except:
                    pass
        return datetime_cols
    
    def _aggregate_data(self, df, x_col, y_col, agg_func, color_col=None):
        """Agrège les données selon la fonction spécifiée."""
        if agg_func == 'Aucune':
            return df
        
        group_cols = [x_col]
        if color_col and color_col != 'Aucune':
            group_cols.append(color_col)
        
        agg_dict = {y_col: agg_func.lower()}
        aggregated = df.groupby(group_cols).agg(agg_dict).reset_index()
        
        return aggregated
    
    def _create_chart(self, dataset, chart_type, x_col, y_col, color_col, agg_func, title):
        """Crée le graphique selon les paramètres sélectionnés."""
        with self.output:
            clear_output(wait=True)
            
            try:
                df = self.data_dict[dataset].copy()
                
                # Convertir les colonnes date si nécessaire
                datetime_cols = self._get_datetime_columns(df)
                for col in datetime_cols:
                    if col in df.columns and df[col].dtype != 'datetime64[ns]':
                        df[col] = pd.to_datetime(df[col])
                
                # Gestion de la couleur
                color_arg = None if color_col == 'Aucune' else color_col
                
                # Agrégation des données si nécessaire
                if chart_type in ['Bar', 'Line', 'Scatter'] and y_col != 'Aucune':
                    if agg_func != 'Aucune':
                        df = self._aggregate_data(df, x_col, y_col, agg_func, color_arg)
                
                # Créer le graphique selon le type
                fig = None
                
                if chart_type == 'Bar':
                    if y_col == 'Aucune':
                        # Compter les occurrences
                        value_counts = df[x_col].value_counts().sort_values(ascending=False)
                        fig = px.bar(
                            x=value_counts.index,
                            y=value_counts.values,
                            title=title or f'Distribution de {x_col}',
                            labels={'x': x_col, 'y': 'Nombre'},
                            color=value_counts.values,
                            color_continuous_scale='Blues'
                        )
                    else:
                        fig = px.bar(
                            df,
                            x=x_col,
                            y=y_col,
                            color=color_arg,
                            title=title or f'{y_col} par {x_col}',
                            labels={x_col: x_col, y_col: y_col}
                        )
                
                elif chart_type == 'Line':
                    fig = px.line(
                        df,
                        x=x_col,
                        y=y_col,
                        color=color_arg,
                        title=title or f'Évolution de {y_col} par {x_col}',
                        labels={x_col: x_col, y_col: y_col},
                        markers=True
                    )
                
                elif chart_type == 'Scatter':
                    fig = px.scatter(
                        df,
                        x=x_col,
                        y=y_col,
                        color=color_arg,
                        title=title or f'{y_col} vs {x_col}',
                        labels={x_col: x_col, y_col: y_col},
                        size=y_col if y_col != 'Aucune' else None
                    )
                
                elif chart_type == 'Pie':
                    # Pour les pie charts, agréger les données
                    if y_col != 'Aucune':
                        pie_data = df.groupby(x_col)[y_col].sum().sort_values(ascending=False)
                    else:
                        pie_data = df[x_col].value_counts()
                    
                    fig = px.pie(
                        values=pie_data.values,
                        names=pie_data.index,
                        title=title or f'Répartition par {x_col}',
                        hole=0.4  # Donut chart
                    )
                    fig.update_traces(textposition='inside', textinfo='percent+label')
                
                elif chart_type == 'Histogram':
                    fig = px.histogram(
                        df,
                        x=x_col,
                        color=color_arg,
                        title=title or f'Distribution de {x_col}',
                        marginal='box',  # Ajouter un box plot
                        nbins=30
                    )
                
                elif chart_type == 'Box':
                    fig = px.box(
                        df,
                        x=x_col,
                        y=y_col,
                        color=color_arg,
                        title=title or f'Distribution de {y_col} par {x_col}',
                        labels={x_col: x_col, y_col: y_col}
                    )
                
                if fig:
                    fig.update_layout(
                        height=600,
                        template='plotly_white',
                        font=dict(size=12),
                        title_font_size=16,
                        showlegend=True
                    )
                    fig.show()
                    
                    # Afficher des statistiques
                    print(f"\n📊 Statistiques du graphique:")
                    print(f"  Dataset: {dataset}")
                    print(f"  Nombre de lignes: {len(df):,}")
                    if y_col != 'Aucune' and y_col in df.columns:
                        print(f"  {y_col} - Min: {df[y_col].min():.2f}, Max: {df[y_col].max():.2f}, Moyenne: {df[y_col].mean():.2f}")
                else:
                    print("❌ Impossible de créer le graphique avec ces paramètres.")
                    
            except Exception as e:
                print(f"❌ Erreur lors de la création du graphique: {str(e)}")
                print(f"Astuce: Vérifiez que les colonnes sélectionnées sont compatibles avec le type de graphique.")
    
    def plot_interactive(self):
        """
        Affiche l'interface interactive pour créer des graphiques.
        """
        print("🎨 GÉNÉRATEUR DE GRAPHIQUES INTERACTIF")
        print("=" * 80)
        print("Sélectionnez les paramètres ci-dessous pour générer un graphique personnalisé.\n")
        
        # Widget pour sélectionner le dataset
        dataset_dropdown = widgets.Dropdown(
            options=list(self.data_dict.keys()),
            description='Dataset:',
            style=self.style,
            layout=self.layout
        )
        
        # Widget pour le type de graphique
        chart_type_dropdown = widgets.Dropdown(
            options=['Bar', 'Line', 'Scatter', 'Pie', 'Histogram', 'Box'],
            description='Type de graphique:',
            style=self.style,
            layout=self.layout
        )
        
        # Widgets pour les axes (seront mis à jour dynamiquement)
        x_dropdown = widgets.Dropdown(
            description='Axe X / Catégorie:',
            style=self.style,
            layout=self.layout
        )
        
        y_dropdown = widgets.Dropdown(
            description='Axe Y / Valeur:',
            style=self.style,
            layout=self.layout
        )
        
        color_dropdown = widgets.Dropdown(
            description='Couleur (optionnel):',
            style=self.style,
            layout=self.layout
        )
        
        # Widget pour l'agrégation
        agg_dropdown = widgets.Dropdown(
            options=['Aucune', 'Sum', 'Mean', 'Count', 'Min', 'Max'],
            description='Agrégation:',
            style=self.style,
            layout=self.layout
        )
        
        # Widget pour le titre
        title_text = widgets.Text(
            description='Titre (optionnel):',
            placeholder='Laissez vide pour titre auto',
            style=self.style,
            layout=self.layout
        )
        
        # Bouton pour générer le graphique
        generate_button = widgets.Button(
            description='📊 Générer le graphique',
            button_style='success',
            layout=Layout(width='300px', height='40px')
        )
        
        def update_columns(*args):
            """Met à jour les options des colonnes en fonction du dataset sélectionné."""
            df = self.data_dict[dataset_dropdown.value]
            
            numeric_cols = self._get_numeric_columns(df)
            categorical_cols = self._get_categorical_columns(df)
            all_cols = df.columns.tolist()
            
            # Mise à jour des options selon le type de graphique
            if chart_type_dropdown.value in ['Bar', 'Pie']:
                x_dropdown.options = categorical_cols + numeric_cols
                y_dropdown.options = ['Aucune'] + numeric_cols
            elif chart_type_dropdown.value == 'Histogram':
                x_dropdown.options = numeric_cols
                y_dropdown.options = ['Aucune']
            elif chart_type_dropdown.value == 'Box':
                x_dropdown.options = categorical_cols
                y_dropdown.options = numeric_cols
            else:  # Line, Scatter
                x_dropdown.options = all_cols
                y_dropdown.options = numeric_cols
            
            color_dropdown.options = ['Aucune'] + categorical_cols
            
            # Sélectionner la première option par défaut
            if x_dropdown.options:
                x_dropdown.value = x_dropdown.options[0]
            if y_dropdown.options:
                y_dropdown.value = y_dropdown.options[0]
            color_dropdown.value = 'Aucune'
        
        def on_generate_click(b):
            """Gestionnaire d'événement pour le bouton de génération."""
            self._create_chart(
                dataset=dataset_dropdown.value,
                chart_type=chart_type_dropdown.value,
                x_col=x_dropdown.value,
                y_col=y_dropdown.value,
                color_col=color_dropdown.value,
                agg_func=agg_dropdown.value,
                title=title_text.value
            )
        
        # Connecter les événements
        dataset_dropdown.observe(update_columns, 'value')
        chart_type_dropdown.observe(update_columns, 'value')
        generate_button.on_click(on_generate_click)
        
        # Initialiser les colonnes
        update_columns()
        
        # Organiser les widgets
        controls_box = VBox([
            HBox([dataset_dropdown, chart_type_dropdown]),
            HBox([x_dropdown, y_dropdown]),
            HBox([color_dropdown, agg_dropdown]),
            title_text,
            generate_button
        ])
        
        # Afficher l'interface
        display(controls_box)
        display(self.output)


def create_merged_datasets(fact_sales, dim_customers, dim_products, dim_employees, dim_time, dim_shippers):
    """
    Crée des datasets fusionnés pour faciliter l'analyse.
    
    Args:
        fact_sales, dim_customers, dim_products, dim_employees, dim_time, dim_shippers: DataFrames
    
    Returns:
        dict: Dictionnaire de datasets prêts pour la visualisation
    """
    # Dataset complet avec toutes les dimensions
    sales_complete = fact_sales.copy()
    
    # Joindre avec les produits
    sales_complete = sales_complete.merge(
        dim_products[['ProductID', 'ProductName', 'CategoryName', 'UnitPrice']],
        on='ProductID',
        how='left',
        suffixes=('', '_prod')
    )
    
    # Joindre avec les clients
    sales_complete = sales_complete.merge(
        dim_customers[['CustomerID', 'CompanyName', 'Country', 'City']],
        on='CustomerID',
        how='left'
    )
    
    # Joindre avec les employés
    sales_complete = sales_complete.merge(
        dim_employees[['EmployeeID', 'FullName', 'Title']],
        on='EmployeeID',
        how='left',
        suffixes=('', '_emp')
    )
    
    # Joindre avec la dimension temporelle
    sales_complete = sales_complete.merge(
        dim_time[['DateKey', 'Date', 'Year', 'Month', 'MonthName', 'Quarter', 'DayOfWeek']],
        on='DateKey',
        how='left'
    )
    
    # Joindre avec les transporteurs
    if 'ShipperID' in fact_sales.columns:
        sales_complete = sales_complete.merge(
            dim_shippers[['ShipperID', 'CompanyName']].rename(columns={'CompanyName': 'ShipperName'}),
            on='ShipperID',
            how='left'
        )
    
    # Convertir la date
    sales_complete['Date'] = pd.to_datetime(sales_complete['Date'])
    
    return {
        'Ventes Complètes': sales_complete,
        'Ventes (Faits)': fact_sales,
        'Clients': dim_customers,
        'Produits': dim_products,
        'Employés': dim_employees,
        'Temps': dim_time,
        'Transporteurs': dim_shippers
    }
