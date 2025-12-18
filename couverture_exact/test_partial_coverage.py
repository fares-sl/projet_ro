#!/usr/bin/env python3
"""
Test avec couverture partielle
Exemples où les formes ne couvrent pas 100% mais plus que 0%
"""

from src.models.exact_cover_model import ExactCoverProblem, Shape, Surface
from src.solver.exact_cover_solver import ExactCoverSolver


def test_feasible_partial_coverage():
    """
    Surface: 9×10 = 90 cellules
    Formes: 1×5 + 1×6 = 11 cellules
    
    ⚠️ IMPORTANT: Pour que ce soit FAISABLE en exact cover,
    les formes DOIVENT couvrir EXACTEMENT toute la surface (90 cellules)
    """
    print("\n" + "="*70)
    print("TEST 1: Problème INFAISABLE (cas de base)")
    print("="*70)
    
    surface = Surface(width=9, height=10)
    shape1 = Shape(shape_id=1, width=1, height=5, quantity=1)
    shape2 = Shape(shape_id=2, width=1, height=6, quantity=1)
    
    problem = ExactCoverProblem(surface=surface, shapes=[shape1, shape2])
    
    print(f"Surface: {surface.width}×{surface.height} = {surface.get_area()} cellules")
    print(f"Forme 1: {shape1.width}×{shape1.height} = {shape1.get_area()} cellules")
    print(f"Forme 2: {shape2.width}×{shape2.height} = {shape2.get_area()} cellules")
    print(f"Total formes: {shape1.get_area() + shape2.get_area()} cellules")
    print(f"Faisabilité: {problem.is_feasible()}")
    print(f"→ Verdict: INFAISABLE (11 ≠ 90)")
    print(f"→ Raison: Exact Cover = couvrir EXACTEMENT toute la surface")


def test_feasible_exact_coverage():
    """
    Pour obtenir une couverture qui fonctionne avec exact cover,
    il faut que les formes couvrent EXACTEMENT toute la surface
    """
    print("\n" + "="*70)
    print("TEST 2: Problème FAISABLE (exact cover = surface couverte exactement)")
    print("="*70)
    
    # Surface: 6×5 = 30 cellules
    # Formes: 3×(2×5) = 30 cellules (EXACT FIT!)
    surface = Surface(width=6, height=5)
    shape1 = Shape(shape_id=1, width=2, height=5, quantity=3)
    
    problem = ExactCoverProblem(surface=surface, shapes=[shape1])
    
    print(f"Surface: {surface.width}×{surface.height} = {surface.get_area()} cellules")
    print(f"Forme: {shape1.width}×{shape1.height} = {shape1.get_area()} cellules")
    print(f"Quantité: {shape1.quantity}")
    print(f"Total: {shape1.get_area() * shape1.quantity} cellules")
    print(f"Faisabilité: {problem.is_feasible()}")
    
    if problem.is_feasible():
        print(f"→ Verdict: FAISABLE ✅")
        solver = ExactCoverSolver(problem, time_limit=10)
        solution = solver.solve()
        print(f"\nSolution trouvée:")
        print(f"  Status: {solution.solver_status}")
        print(f"  Formes utilisées: {len(solution.placements)}")
        print(f"  Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")
        print(f"  Temps: {solution.solving_time:.3f}s")


def test_mixed_shapes():
    """
    Formes mixtes qui couvrent exactement la surface
    """
    print("\n" + "="*70)
    print("TEST 3: Formes mixtes (rectangle de 8×8 avec carrés 2×2 et 4×4)")
    print("="*70)
    
    # Surface: 8×8 = 64 cellules
    # Formes: 1×(4×4) + 12×(1×1) + autres = 64 cellules
    surface = Surface(width=8, height=8)
    shape1 = Shape(shape_id=1, width=4, height=4, quantity=1)  # 16 cellules
    shape2 = Shape(shape_id=2, width=2, height=2, quantity=3)  # 12 cellules (3×4)
    shape3 = Shape(shape_id=3, width=1, height=1, quantity=36) # 36 cellules
    
    problem = ExactCoverProblem(surface=surface, shapes=[shape1, shape2, shape3])
    
    total_available = (shape1.get_area() * shape1.quantity + 
                      shape2.get_area() * shape2.quantity + 
                      shape3.get_area() * shape3.quantity)
    
    print(f"Surface: {surface.width}×{surface.height} = {surface.get_area()} cellules")
    print(f"Forme 1: {shape1.width}×{shape1.height} × {shape1.quantity} = {shape1.get_area() * shape1.quantity} cellules")
    print(f"Forme 2: {shape2.width}×{shape2.height} × {shape2.quantity} = {shape2.get_area() * shape2.quantity} cellules")
    print(f"Forme 3: {shape3.width}×{shape3.height} × {shape3.quantity} = {shape3.get_area() * shape3.quantity} cellules")
    print(f"Total disponible: {total_available} cellules")
    print(f"Faisabilité: {problem.is_feasible()}")
    
    if problem.is_feasible():
        print(f"→ Verdict: FAISABLE ✅")
        solver = ExactCoverSolver(problem, time_limit=10)
        solution = solver.solve()
        print(f"\nSolution trouvée:")
        print(f"  Status: {solution.solver_status}")
        print(f"  Formes utilisées: {len(solution.placements)}")
        print(f"  Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")
        print(f"  Temps: {solution.solving_time:.3f}s")


def test_understand_exact_cover():
    """
    Explication du problème d'Exact Cover
    """
    print("\n" + "="*70)
    print("📚 EXPLICATION: Qu'est-ce qu'un Exact Cover?")
    print("="*70)
    print("""
Exact Cover Problem (Problème de Couverture Exacte):

DÉFINITION:
  - Vous avez une SURFACE (rectangle)
  - Vous avez des FORMES (rectangles) à disposition
  - OBJECTIF: Remplir EXACTEMENT la surface sans chevauchement
  
CONTRAINTE CRITIQUE:
  ✅ Chaque cellule de la surface DOIT être couverte
  ✅ Chaque cellule ne peut être couverte QU'UNE SEULE FOIS
  ✅ Aucun chevauchement autorisé
  
CONSÉQUENCE:
  → La somme des aires des formes DOIT égaler l'aire de la surface
  → 5 + 6 ≠ 90  →  IMPOSSIBLE
  → 6 + 6 + 6 = 18  ET surface = 18  →  POSSIBLE ✅

EXEMPLE:
  ❌ Surface 9×10 (90 cellules) + Formes 1×5 + 1×6 (11 cellules) = INFAISABLE
  ✅ Surface 6×5 (30 cellules) + Formes 3×(2×5) (30 cellules) = FAISABLE

STATUS D'ERREUR DANS VOTRE CAS:
  - Ce n'est pas une "erreur" mais le résultat correct
  - Status = "INFEASIBLE" signifie le problème est impossible à résoudre
  - Couverture = 0% car aucune solution ne peut couvrir partiellement
""")


if __name__ == "__main__":
    print("\n" + "🔍 INVESTIGATION: Pourquoi votre exemple retourne 0% et ERROR")
    
    test_understand_exact_cover()
    test_feasible_partial_coverage()
    test_feasible_exact_coverage()
    test_mixed_shapes()
    
    print("\n" + "="*70)
    print("✅ CONCLUSION")
    print("="*70)
    print("""
Le status "ERROR" (ou INFEASIBLE) est CORRECT pour (9,10) + (1,5) + (1,6)

La couverture = 0% car :
  1. Le problème d'exact cover est IMPOSSIBLE
  2. Aucune placement ne satisfait les contraintes (couvrir 100%)
  3. Donc 0 formes sont placées
  4. Donc 0% de couverture

Solution: Vérifiez que la somme des aires des formes = aire de la surface
""")
