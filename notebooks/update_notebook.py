# Script pour ajouter la section interactive au notebook
import json
import sys

# Charger le notebook
with open('notebooks/analyse_northwind.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Nouvelles cellules à ajouter
new_cells = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 7. Générateur de Graphiques Interactif 🎨\n",
            "\n",
            "Cette section permet de créer des graphiques personnalisés de manière interactive,\n",
            "sans écrire de code. Utilisez les widgets ci-dessous pour explorer les données."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Importer le module de visualisation interactive\n",
            "from visualization_utils import InteractiveGraphGenerator, create_merged_datasets\n",
            "\n",
            "print(\"✅ Module de visualisation interactive chargé\")"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Créer des datasets fusionnés pour faciliter l'analyse\n",
            "datasets = create_merged_datasets(\n",
            "    fact_sales=fact_sales,\n",
            "    dim_customers=dim_customers,\n",
            "    dim_products=dim_products,\n",
            "    dim_employees=dim_employees,\n",
            "    dim_time=dim_time,\n",
            "    dim_shippers=dim_shippers\n",
            ")\n",
            "\n",
            "print(\"✅ Datasets fusionnés créés\")\n",
            "print(\"\\nDatasets disponibles:\")\n",
            "for name, df in datasets.items():\n",
            "    print(f\"  - {name}: {len(df):,} lignes, {len(df.columns)} colonnes\")"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Créer le générateur interactif\n",
            "generator = InteractiveGraphGenerator(datasets)\n",
            "\n",
            "# Afficher l'interface interactive\n",
            "generator.plot_interactive()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "### Guide d'utilisation\n",
            "\n",
            "**Exemples de visualisations à essayer:**\n",
            "\n",
            "1. **Ventes par catégorie** (Bar)\n",
            "   - Dataset: Ventes Complètes\n",
            "   - Type: Bar\n",
            "   - Axe X: CategoryName\n",
            "   - Axe Y: TotalAmount\n",
            "   - Agrégation: Sum\n",
            "\n",
            "2. **Évolution temporelle** (Line)\n",
            "   - Dataset: Ventes Complètes\n",
            "   - Type: Line\n",
            "   - Axe X: Date\n",
            "   - Axe Y: TotalAmount\n",
            "   - Agrégation: Sum\n",
            "\n",
            "3. **Répartition par pays** (Pie)\n",
            "   - Dataset: Ventes Complètes\n",
            "   - Type: Pie\n",
            "   - Axe X: Country\n",
            "   - Axe Y: TotalAmount\n",
            "\n",
            "4. **Distribution des prix** (Histogram)\n",
            "   - Dataset: Produits\n",
            "   - Type: Histogram\n",
            "   - Axe X: UnitPrice\n",
            "\n",
            "5. **Ventes par employé** (Box)\n",
            "   - Dataset: Ventes Complètes\n",
            "   - Type: Box\n",
            "   - Axe X: FullName\n",
            "   - Axe Y: TotalAmount\n",
            "\n",
            "**Conseils:**\n",
            "- Utilisez l'agrégation 'Sum' pour les totaux, 'Mean' pour les moyennes\n",
            "- La couleur permet de segmenter par une dimension supplémentaire\n",
            "- Laissez le titre vide pour une génération automatique"
        ]
    }
]

# Ajouter les nouvelles cellules
notebook['cells'].extend(new_cells)

# Sauvegarder le notebook
with open('notebooks/analyse_northwind.ipynb', 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=4, ensure_ascii=False)

print("Notebook mise a jour avec succes!")
print(f"   Nombre total de cellules: {len(notebook['cells'])}")
