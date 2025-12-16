# ANALYSE DU SCHÉMA NORTHWIND

## Source: instnwnd.sql

### Tables Principales (8 tables)

#### 1. **Employees** (Employés)
- **Clé primaire**: EmployeeID
- **Colonnes principales**: FirstName, LastName, Title, BirthDate, HireDate, City, Country, ReportsTo
- **Relations**: Auto-référence (ReportsTo → EmployeeID) pour la hiérarchie

#### 2. **Categories** (Catégories de produits)
- **Clé primaire**: CategoryID  
- **Colonnes**: CategoryName, Description, Picture

#### 3. **Customers** (Clients)
- **Clé primaire**: CustomerID (5 caractères)
- **Colonnes**: CompanyName, ContactName, ContactTitle, Address, City, Region, PostalCode, Country, Phone, Fax

#### 4. **Suppliers** (Fournisseurs)
- **Clé primaire**: SupplierID
- **Colonnes**: CompanyName, ContactName, Address, City, Country, Phone, HomePage

#### 5. **Products** (Produits)
- **Clé primaire**: ProductID
- **Colonnes**: ProductName, SupplierID, CategoryID, QuantityPerUnit, UnitPrice, UnitsInStock, UnitsOnOrder, ReorderLevel, Discontinued
- **Relations**: 
  - FK → Categories (CategoryID)
  - FK → Suppliers (SupplierID)

#### 6. **Shippers** (Transporteurs)
- **Clé primaire**: ShipperID
- **Colonnes**: CompanyName, Phone

#### 7. **Orders** (Commandes)
- **Clé primaire**: OrderID
- **Colonnes**: CustomerID, EmployeeID, OrderDate, RequiredDate, ShippedDate, ShipVia, Freight, ShipName, ShipAddress, ShipCity, ShipCountry
- **Relations**:
  - FK → Customers (CustomerID)
  - FK → Employees (EmployeeID)
  - FK → Shippers (ShipVia)

#### 8. **Order Details** (Détails de commande)
- **Clé primaire composite**: (OrderID, ProductID)
- **Colonnes**: UnitPrice, Quantity, Discount
- **Relations**:
  - FK → Orders (OrderID)
  - FK → Products (ProductID)

### Tables Secondaires (5 tables)

9. **Region** (Régions)
10. **Territories** (Territoires)
11. **EmployeeTerritories** (Employés-Territoires) - table de liaison
12. **CustomerDemographics** (Démographie clients)
13. **CustomerCustomerDemo** (Clients-Démographie) - table de liaison

---

## Modèle de Données

### Schéma en Étoile Potentiel

**Table de Faits:**
- **FactSales** (basée sur Order Details)
  - OrderID, ProductID, Quantity, UnitPrice, Discount
  - TotalAmount = Quantity * UnitPrice * (1 - Discount)

**Dimensions:**
- **DimCustomers** ← Customers
- **DimProducts** ← Products + Categories
- **DimEmployees** ← Employees
- **DimTime** ← dérivée de Orders.OrderDate
- **DimShippers** ← Shippers
- **DimSuppliers** ← Suppliers

### Relations Clés
```
Orders (1) ←→ (N) Order Details
Order Details (N) ←→ (1) Products
Products (N) ←→ (1) Categories
Products (N) ←→ (1) Suppliers
Orders (N) ←→ (1) Customers
Orders (N) ←→ (1) Employees
Orders (N) ←→ (1) Shippers
Employees (N) ←→ (1) Employees (hiérarchie)
```

---

## KPIs Potentiels

### Ventes
- Chiffre d'affaires total
- Ventes par catégorie
- Ventes par produit
- Ventes par employé
- Ventes par client
- Ventes par région/pays

### Performance
- Top 10 produits
- Top 10 clients
- Performance des employés
- Taux de remise moyen
- Délai de livraison moyen

### Inventaire
- Stock disponible
- Produits en rupture
- Niveau de réapprovisionnement

### Temporel
- Évolution des ventes (mensuelle, trimestrielle, annuelle)
- Saisonnalité
- Tendances

---

## Prochaines Étapes ETL

1. **Extraction**: Lire la base Access `Northwind 2012.accdb`
2. **Transformation**:
   - Créer une table de faits FactSales
   - Créer les dimensions dénormalisées
   - Créer la dimension temporelle
   - Calculer les métriques (TotalAmount, etc.)
3. **Chargement**: Sauvegarder en CSV/Parquet dans `/data/processed`
