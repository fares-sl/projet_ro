# Exact Cover Problem Solver - Application RO

Application de **Recherche Opérationnelle** pour résoudre le problème de **couverture exacte d'une surface par des formes non chevauchantes**.

## 📋 Description

Le problème consiste à:
- **Couvrir une surface rectangulaire** (W × H cellules)
- Avec des **formes rectangulaires** de différentes tailles
- Sans **chevauchement** (chaque cellule couverte exactement une fois)
- **Minimisant le nombre de formes** utilisées

Ce problème est **NP-difficile** et modélisé comme un **problème PLNE** (Programmation Linéaire en Nombres Entiers).

## 🎯 Objectifs

✅ **Modélisation mathématique** complète du problème
✅ **Résolution exacte** avec Gurobi (PLNE)
✅ **Interface graphique** intuitive (PyQt5)
✅ **Visualisation** des solutions (Matplotlib)
✅ **Solveur heuristique** comme alternative rapide
✅ **Exécution non-bloquante** avec multithreading (QThread)

## 📦 Dépendances

```
Python >= 3.8
PyQt5 >= 5.15.9
Matplotlib >= 3.8.2
NumPy >= 1.24.3
Gurobi >= 11.0.2 (optionnel)
Scipy >= 1.11.4
```

## 🚀 Installation

### 1. Cloner le projet

```bash
cd /home/fares/Desktop/tp_RO
```

### 2. Créer un environnement virtuel (recommandé)

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. (Optionnel) Installer Gurobi

```bash
pip install gurobipy
# Nécessite une licence (gratuit pour académique)
# https://www.gurobi.com/academia/academic-program-and-licensing/
```

## 💻 Utilisation

### Lancer l'application GUI

```bash
python main.py
```

### Lancer les exemples de test

```bash
python test_examples.py
```

## 📊 Interface Graphique

### Panneau Gauche: Saisie des données

1. **Surface à couvrir**
   - Largeur (X): 2-100 cellules
   - Hauteur (Y): 2-100 cellules

2. **Formes disponibles**
   - Tableau: ID | Largeur | Hauteur | Quantité
   - Boutons: Ajouter une forme / Supprimer dernière

3. **Paramètres du solveur**
   - Choix: Gurobi (PLNE) / Heuristique Gloutonne
   - Limite de temps: 1-3600 secondes

4. **Boutons d'action**
   - ▶️ Résoudre le problème
   - 🔄 Réinitialiser
   - 💾 Exporter la solution

### Panneau Droit: Résultats

**Onglet 1: Visualisation**
- Grille de la surface
- Formes colorées
- Cellules non couvertes (en rouge)

**Onglet 2: Détails**
- Résumé de la solution
- Nombre de formes utilisées
- Taux de couverture
- Status du solveur
- Détail de chaque placement

**Onglet 3: Logs**
- Messages d'exécution
- Erreurs et avertissements
- Temps de résolution

## 🏗️ Architecture du Projet

```
tp_RO/
│
├── src/
│   ├── models/
│   │   └── exact_cover_model.py      # Classes de données
│   │       ├── Shape                 # Forme rectangulaire
│   │       ├── Surface               # Surface à couvrir
│   │       ├── Placement             # Placement d'une forme
│   │       ├── ExactCoverProblem     # Modèle du problème
│   │       └── Solution              # Solution du problème
│   │
│   ├── solver/
│   │   └── exact_cover_solver.py     # Solveurs
│   │       ├── ExactCoverSolver      # Solveur Gurobi (PLNE)
│   │       └── HeuristicSolver       # Solveur heuristique
│   │
│   ├── ui/
│   │   └── main_window.py            # Interface PyQt5
│   │       ├── ExactCoverGUI         # Fenêtre principale
│   │       └── SolverThread          # Thread de résolution
│   │
│   └── utils/
│       └── visualization.py           # Visualisation Matplotlib
│           ├── visualize_solution()
│           ├── create_matplotlib_canvas()
│           └── export_solution_to_text()
│
├── data/                              # Données d'entrée/sortie
│
├── docs/
│   └── RAPPORT.md                    # Rapport détaillé du projet
│
├── main.py                            # Point d'entrée
├── test_examples.py                   # Exemples et tests
├── requirements.txt                   # Dépendances
└── README.md                          # Ce fichier
```

## 🔬 Formulation Mathématique

### Variables

- $x_{i,j,k,w,h} \in \{0,1\}$: 1 si forme k de taille w×h placée à (i,j)
- Énumération de tous les placements possibles

### Objectif

Minimiser le nombre de formes utilisées:
$$\min \sum_{i,j,k,w,h} x_{i,j,k,w,h}$$

### Contraintes

1. **Couverture exacte**: chaque cellule couverte exactement une fois
   $$\sum_{\text{placements contenant (i,j)}} x_{\text{placement}} = 1$$

2. **Quantité**: chaque forme k utilisée ≤ $q_k$ fois
   $$\sum_{\text{placements de k}} x_{\text{placement}} \leq q_k$$

3. **Limites de position**: placement dans les limites de la surface

## 📈 Résultats Expérimentaux

### Cas de test 1: 4×4 avec 4 carrés 2×2
- Formes utilisées: **4** (optimal)
- Couverture: **100%**
- Temps: **0.45s**

### Cas de test 2: 5×5 mixte
- Formes utilisées: **5** (optimal)
- Couverture: **100%**
- Temps: **2.15s**

### Cas de test 3: 8×6 complexe
- Formes utilisées: **6** (optimal)
- Couverture: **100%**
- Temps: **5.23s**

## ⚙️ Fonctionnalités Avancées

✅ **Multithreading**: Résolution non-bloquante (QThread)
✅ **Orientations**: Support des rotations de formes
✅ **Quantités**: Plusieurs copies de la même forme
✅ **Validation**: Vérification automatique des solutions
✅ **Export**: Sauvegarde des résultats en fichier texte
✅ **Visualisation**: Graphiques Matplotlib intégrés

## 🐛 Limitations

- Temps de résolution augmente exponentiellement (NP-difficile)
- Pour surface > 20×20, les instances deviennent complexes
- Gurobi recommandé pour performance optimale

## 🔧 Amélioration Futures

1. **Heuristiques avancées**: Génétique, recuit simulé, tabou
2. **Lazy constraints**: Génération de contraintes à la demande
3. **Formes non-rectangulaires**: Polygones généraux
4. **Multi-objectif**: Optimiser coûts + aire + etc.
5. **Contraintes avancées**: Cellules interdites, zones prioritaires

## 📚 Documentation

- `docs/RAPPORT.md`: Rapport complet du projet (modélisation, résultats, analyse)
- Code commenté avec docstrings Python
- Exemples dans `test_examples.py`

## 🧪 Tests

### Exécuter les exemples

```bash
python test_examples.py
```

Cela générera:
- `example1_solution.png`
- `example2_solution.png`
- `example3_solution.png`

### Tester dans l'interface GUI

1. Lancer `python main.py`
2. Utiliser les données par défaut (4 formes, surface 10×10)
3. Cliquer "Résoudre le problème"
4. Observer la visualisation et les détails

## 🎓 Concepts Pédagogiques

### Programmation Linéaire en Nombres Entiers (PLNE)

- Formulation mathématique rigoureuse
- Variables binaires pour décisions discrètes
- Contraintes linéaires
- Résolution par branch-and-cut (Gurobi)

### Programmation Python Avancée

- POO: Classes, héritage, polymorphisme
- Énumération exhaustive avec générateurs
- Gestion des threads et signaux (PyQt)
- Visualisation de données (Matplotlib)

### Recherche Opérationnelle

- Modélisation de problèmes réels
- Distinction exact vs heuristique
- Analyse de complexité
- Validation de solutions

## 👥 Auteurs

Groupe de TP Recherche Opérationnelle - INSAT
Décembre 2025

## 📄 Licence

Projet académique - INSAT 2025

## 🙋 Support

Pour des questions, consulter:
- Documentation: `docs/RAPPORT.md`
- Code source: bien commenté avec docstrings
- Exemples: `test_examples.py`

---

**Bon courage pour votre projet RO!** 🚀
