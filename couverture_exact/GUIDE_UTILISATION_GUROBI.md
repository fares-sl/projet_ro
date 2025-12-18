#!/usr/bin/env python3
"""
EXPLICATION COMPLÈTE: Comment Gurobi est utilisé dans le projet

Ce document montre les parties clés du code Gurobi
"""

print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║              GUIDE COMPLET: UTILISATION DE GUROBI DANS LE PROJET             ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝


═══════════════════════════════════════════════════════════════════════════════
1. IMPORT ET INITIALISATION (src/solver/exact_cover_solver.py)
═══════════════════════════════════════════════════════════════════════════════

CODE:
------

import gurobipy as gp
from gurobipy import GRB

# Créer le modèle Gurobi
env = gp.Env()
self.model = gp.Model("ExactCover", env=env)

# Désactiver l'output si verbose=False
if not self.verbose:
    self.model.setParam(GRB.Param.OutputFlag, 0)

# Définir la limite de temps (300 secondes par défaut)
self.model.setParam(GRB.Param.TimeLimit, self.time_limit)

EXPLICATION:
-----------
• gp.Env(): Crée l'environnement Gurobi
• gp.Model(): Crée le modèle d'optimisation
• setParam(): Configure les paramètres du solveur


═══════════════════════════════════════════════════════════════════════════════
2. VARIABLES DE DÉCISION (src/solver/exact_cover_solver.py)
═══════════════════════════════════════════════════════════════════════════════

CODE:
------

# Générer tous les placements possibles
possible_placements = self._generate_placements()

# Pour chaque placement, créer une variable binaire
placement_vars = {}
for idx, (shape, x, y, w, h) in enumerate(possible_placements):
    placement_vars[idx] = self.model.addVar(
        vtype=GRB.BINARY,      # Variable binaire (0 ou 1)
        name=f"x_{idx}"        # Nom pour les logs
    )

self.model.update()

EXPLICATION:
-----------
• addVar(vtype=GRB.BINARY): Crée une variable x[i] ∈ {0,1}
  - x[i] = 1: Placement i est utilisé
  - x[i] = 0: Placement i n'est pas utilisé
• GRB.BINARY: Type de variable (0 ou 1)
• model.update(): Met à jour le modèle après ajout de variables


═══════════════════════════════════════════════════════════════════════════════
3. FONCTION OBJECTIF (src/solver/exact_cover_solver.py)
═══════════════════════════════════════════════════════════════════════════════

CODE:
------

# Objectif: Minimiser le nombre de formes utilisées
self.model.setObjective(
    gp.quicksum(placement_vars[idx] for idx in placement_vars),
    GRB.MINIMIZE
)

EXPLICATION:
-----------
• setObjective(): Définit la fonction à minimiser/maximiser
• gp.quicksum(): Somme rapide optimisée par Gurobi
• GRB.MINIMIZE: Minimiser la somme

FORMULE MATHÉMATIQUE:
  min Z = ∑ x[i]
  où x[i] ∈ {0,1}


═══════════════════════════════════════════════════════════════════════════════
4. CONTRAINTES (src/solver/exact_cover_solver.py)
═══════════════════════════════════════════════════════════════════════════════

A. CONTRAINTE DE COUVERTURE EXACTE:
------------------------------------

CODE:
# Pour chaque cellule, déterminer quels placements la couvrent
for cell_idx in range(surface_cells):
    cell_x = cell_idx % surface.width
    cell_y = cell_idx // surface.width
    cell_coverage[cell_idx] = []

# Lister les placements couvrant chaque cellule
for idx, (shape, x, y, w, h) in enumerate(possible_placements):
    for px in range(x, x + w):
        for py in range(y, y + h):
            cell_idx = py * surface.width + px
            cell_coverage[cell_idx].append(placement_vars[idx])

# Ajouter la contrainte: chaque cellule doit être couverte exactement une fois
for cell_idx, covering_vars in cell_coverage.items():
    if covering_vars:  # Si la cellule peut être couverte
        self.model.addConstr(
            gp.quicksum(covering_vars) == 1,
            name=f"cover_{cell_idx}"
        )

EXPLICATION:
-----------
• addConstr(): Ajoute une contrainte au modèle
• gp.quicksum(...) == 1: Chaque cellule couverte par EXACTEMENT 1 placement

FORMULE MATHÉMATIQUE:
  Pour chaque cellule c:
    ∑(x[i] pour tous i couvrant c) = 1


B. CONTRAINTE DE QUANTITÉ:
---------------------------

CODE:
# Pour chaque forme, limiter le nombre d'utilisations
shape_usage = {shape.shape_id: [] for shape in self.problem.shapes}
for idx, (shape, x, y, w, h) in enumerate(possible_placements):
    shape_usage[shape.shape_id].append(placement_vars[idx])

for shape in self.problem.shapes:
    if shape.quantity > 0:
        self.model.addConstr(
            gp.quicksum(shape_usage[shape.shape_id]) <= shape.quantity,
            name=f"qty_{shape.shape_id}"
        )

EXPLICATION:
-----------
• Limiter chaque forme à sa quantité maximale
• Si une forme peut être utilisée 3 fois: ≤ 3

FORMULE MATHÉMATIQUE:
  Pour chaque forme k:
    ∑(x[i] pour tous i utilisant forme k) ≤ quantity[k]


═══════════════════════════════════════════════════════════════════════════════
5. RÉSOLUTION DU MODÈLE (src/solver/exact_cover_solver.py)
═══════════════════════════════════════════════════════════════════════════════

CODE:
------

# Résoudre le modèle
self.model.optimize()

# Enregistrer le temps de résolution
self.solving_time = time.time() - start_time

# Extraire la solution
return self._extract_solution(placement_vars, possible_placements, start_time)

EXPLICATION:
-----------
• optimize(): Lance l'algorithme Gurobi (Branch-and-Cut)
• Gurobi trouve la solution optimale ou la meilleure trouvée avant timeout


═══════════════════════════════════════════════════════════════════════════════
6. EXTRACTION DE LA SOLUTION (src/solver/exact_cover_solver.py)
═══════════════════════════════════════════════════════════════════════════════

CODE:
------

# Déterminer le status de résolution
if self.model.status == GRB.OPTIMAL:
    status = "OPTIMAL"
    is_optimal = True
elif self.model.status == GRB.TIME_LIMIT:
    status = "TIME_LIMIT"
    is_optimal = False
elif self.model.status == GRB.INFEASIBLE:
    status = "INFEASIBLE"
    is_optimal = False
    logger.error("Le modèle est infaisable")
    return self._create_empty_solution(start_time, status="INFEASIBLE")
elif self.model.status == GRB.UNBOUNDED:
    status = "UNBOUNDED"
    is_optimal = False
else:
    status = f"UNKNOWN({self.model.status})"
    is_optimal = False

# Récupérer les placements sélectionnés
if self.model.status in [GRB.OPTIMAL, GRB.TIME_LIMIT, GRB.SUBOPTIMAL]:
    for idx, var in placement_vars.items():
        if var.X > 0.5:  # Si la variable = 1 (sélectionnée)
            shape, x, y, w, h = possible_placements[idx]
            placement = Placement(shape, x, y, w, h)
            placements.append(placement)

# Créer l'objet Solution
solution = Solution(
    problem=self.problem,
    placements=placements,
    objective_value=len(placements),
    covered_cells=len(covered),
    total_cells=total_cells,
    is_optimal=is_optimal,
    solver_status=status,
    solving_time=self.solving_time
)

EXPLICATION:
-----------
• self.model.status: Récupère le status de Gurobi
• var.X: Récupère la valeur de la variable après résolution
• Si var.X > 0.5: La variable est à 1 (sélectionnée)


═══════════════════════════════════════════════════════════════════════════════
7. STATUS GUROBI (GRB.Param)
═══════════════════════════════════════════════════════════════════════════════

Code    | Signification
--------|---------------------------------------------------------------
OPTIMAL | Solution optimale trouvée ✅
INFEASIBLE | Impossible de satisfaire les contraintes ❌
TIME_LIMIT | Limite de temps atteinte (meilleure solution trouvée)
SUBOPTIMAL | Solution trouvée mais non-optimale
UNBOUNDED | Fonction objectif illimitée (cas rare)
UNKNOWN | État inconnu


═══════════════════════════════════════════════════════════════════════════════
8. FORMULATION COMPLÈTE PLNE (Integer Linear Programming)
═══════════════════════════════════════════════════════════════════════════════

VARIABLES:
-----------
x[i] ∈ {0,1} pour i = 1,...,n
  où x[i] = 1 si placement i est sélectionné, 0 sinon

FONCTION OBJECTIF:
-------------------
min Z = ∑ x[i]
    i
(Minimiser le nombre de placements/formes utilisées)

CONTRAINTES:
--------------
1. Couverture exacte:
   Pour chaque cellule c:
     ∑(x[i] : placement i couvre cellule c) = 1

2. Quantité:
   Pour chaque forme k:
     ∑(x[i] : placement i utilise forme k) ≤ quantity[k]

3. Intégrité:
   x[i] ∈ {0,1}


═══════════════════════════════════════════════════════════════════════════════
9. ALGORITHME GUROBI UTILISÉ
═══════════════════════════════════════════════════════════════════════════════

Gurobi utilise l'algorithme: BRANCH-AND-CUT

Étapes:
1. Relâchement linéaire: Résoudre avec variables continues [0,1]
2. Branching: Diviser le problème en sous-problèmes
3. Cutting planes: Ajouter des contraintes valides pour renforcer les bornes
4. Pruning: Éliminer les sous-problèmes non-prometteurs
5. Répéter jusqu'à trouver la solution optimale ou timeout

Résultat: Solution entière optimale (si possible)


═══════════════════════════════════════════════════════════════════════════════
10. EXEMPLE COMPLET: Surface 4×4 avec 4 carrés 2×2
═══════════════════════════════════════════════════════════════════════════════

DONNÉES:
--------
Surface: 4×4 = 16 cellules
Formes: 4×(2×2) = 16 cellules

PLACEMENTS POSSIBLES:
---------------------
Placement 0: (2×2) à position (0,0)
Placement 1: (2×2) à position (2,0)
Placement 2: (2×2) à position (0,2)
Placement 3: (2×2) à position (2,2)
... (autres orientations possibles)

VARIABLES:
----------
x[0], x[1], x[2], x[3], ... (une par placement possible)

CONTRAINTES:
------------
Cellule (0,0): x[0] = 1 (couverte par placement 0 seulement)
Cellule (0,1): x[0] = 1 (couverte par placement 0 seulement)
Cellule (1,0): x[0] = 1 (couverte par placement 0 seulement)
Cellule (1,1): x[0] = 1 (couverte par placement 0 seulement)
Cellule (2,0): x[1] = 1 (couverte par placement 1 seulement)
... (16 contraintes au total)

SOLUTION OPTIMALE:
------------------
x[0] = 1, x[1] = 1, x[2] = 1, x[3] = 1
Tous autres x[i] = 0

Objectif: Z = 1+1+1+1 = 4 (4 formes utilisées)
Status: OPTIMAL ✅
Couverture: 16/16 cellules (FULLY COVERED)


═══════════════════════════════════════════════════════════════════════════════
11. PERFORMANCE
═══════════════════════════════════════════════════════════════════════════════

Temps de résolution typique:
• Problème 4×4: < 0.01 secondes
• Problème 10×10: 0.01-0.1 secondes
• Problème 20×20: 0.1-1 second
• Problème complexe: Jusqu'à TimeLimit (300s par défaut)

Gurobi est très rapide grâce à:
• Optimisations internes
• Parallélisation automatique
• Cutting planes avancés
• Heuristiques efficaces


═══════════════════════════════════════════════════════════════════════════════
RÉSUMÉ
═══════════════════════════════════════════════════════════════════════════════

✅ Gurobi résout le problème d'Exact Cover via PLNE (Programmation Linéaire Entière)
✅ Variables binaires x[i] ∈ {0,1} représentent l'utilisation de chaque placement
✅ Contrainte de couverture exacte: chaque cellule couverte exactement une fois
✅ Contrainte de quantité: limiter l'utilisation de chaque forme
✅ Objectif: minimiser le nombre de formes utilisées
✅ Algorithme: Branch-and-Cut de Gurobi
✅ Résultat: Solution optimale ou meilleure trouvée avant timeout

═══════════════════════════════════════════════════════════════════════════════
""")
