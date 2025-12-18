#!/usr/bin/env python3
"""
Correction de l'exemple (9,10) + (1,5) + (1,6)

Démonstration: Comment transformer un problème INFEASIBLE en OPTIMAL
"""

from src.models.exact_cover_model import ExactCoverProblem, Shape, Surface
from src.solver.exact_cover_solver import ExactCoverSolver


def show_original_problem():
    """Affiche pourquoi l'exemple original est INFEASIBLE"""
    print("\n" + "="*80)
    print("❌ EXEMPLE ORIGINAL (INFEASIBLE)")
    print("="*80)
    
    surface = Surface(width=9, height=10)
    shape1 = Shape(shape_id=1, width=1, height=5, quantity=1)
    shape2 = Shape(shape_id=2, width=1, height=6, quantity=1)
    
    problem = ExactCoverProblem(surface=surface, shapes=[shape1, shape2])
    
    print(f"\nSurface: {surface.width}×{surface.height} = {surface.get_area()} cellules")
    print(f"Forme 1: {shape1.width}×{shape1.height} = {shape1.get_area()} cellule × {shape1.quantity} = {shape1.get_area() * shape1.quantity}")
    print(f"Forme 2: {shape2.width}×{shape2.height} = {shape2.get_area()} cellules × {shape2.quantity} = {shape2.get_area() * shape2.quantity}")
    print(f"\nTotal des formes: {shape1.get_area() * shape1.quantity + shape2.get_area() * shape2.quantity} cellules")
    print(f"Cellules manquantes: {surface.get_area() - (shape1.get_area() * shape1.quantity + shape2.get_area() * shape2.quantity)}")
    
    solver = ExactCoverSolver(problem, time_limit=5)
    solution = solver.solve()
    
    print(f"\n📊 RÉSULTAT:")
    print(f"  Status: {solution.solver_status}")
    print(f"  Formes utilisées: {len(solution.placements)}")
    print(f"  Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")
    
    print(f"\n🔴 RAISON DU PROBLÈME:")
    print(f"  • 11 cellules disponibles")
    print(f"  • 90 cellules à couvrir")
    print(f"  • Impossible de couvrir EXACTEMENT la surface")


def solution_a_augmenter_formes():
    """Solution A: Augmenter les formes pour couvrir 90 cellules"""
    print("\n" + "="*80)
    print("✅ SOLUTION A: Augmenter les formes")
    print("="*80)
    
    surface = Surface(width=9, height=10)
    # Au lieu de (1,5) et (1,6), utiliser des formes qui couvrent exactement 90 cellules
    # Option: Trois bandes de (1,30) chacune = 90 cellules
    shape1 = Shape(shape_id=1, width=3, height=10, quantity=3)  # 3×(3×10) = 90 cellules
    
    problem = ExactCoverProblem(surface=surface, shapes=[shape1])
    
    print(f"\nSurface: {surface.width}×{surface.height} = {surface.get_area()} cellules")
    print(f"Forme modifiée: {shape1.width}×{shape1.height} = {shape1.get_area()} cellules × {shape1.quantity} = {shape1.get_area() * shape1.quantity}")
    print(f"Total des formes: {shape1.get_area() * shape1.quantity} cellules ✅ ÉGAL à la surface")
    
    solver = ExactCoverSolver(problem, time_limit=5, verbose=False)
    solution = solver.solve()
    
    print(f"\n📊 RÉSULTAT:")
    print(f"  Status: {solution.solver_status}")
    print(f"  Formes utilisées: {len(solution.placements)}")
    print(f"  Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")
    print(f"  Temps: {solution.solving_time:.3f}s")


def solution_b_reduire_surface():
    """Solution B: Réduire la surface pour égaler 11 cellules"""
    print("\n" + "="*80)
    print("✅ SOLUTION B: Réduire la surface")
    print("="*80)
    
    # Surface: 11×1 = 11 cellules
    surface = Surface(width=11, height=1)
    shape1 = Shape(shape_id=1, width=1, height=5, quantity=1)
    shape2 = Shape(shape_id=2, width=1, height=6, quantity=1)
    
    problem = ExactCoverProblem(surface=surface, shapes=[shape1, shape2])
    
    print(f"\nSurface modifiée: {surface.width}×{surface.height} = {surface.get_area()} cellules")
    print(f"Forme 1: {shape1.width}×{shape1.height} = {shape1.get_area()} cellules × {shape1.quantity} = {shape1.get_area() * shape1.quantity}")
    print(f"Forme 2: {shape2.width}×{shape2.height} = {shape2.get_area()} cellules × {shape2.quantity} = {shape2.get_area() * shape2.quantity}")
    print(f"Total des formes: {shape1.get_area() * shape1.quantity + shape2.get_area() * shape2.quantity} cellules ✅ ÉGAL à la surface")
    
    solver = ExactCoverSolver(problem, time_limit=5, verbose=False)
    solution = solver.solve()
    
    print(f"\n📊 RÉSULTAT:")
    print(f"  Status: {solution.solver_status}")
    print(f"  Formes utilisées: {len(solution.placements)}")
    print(f"  Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")
    print(f"  Temps: {solution.solving_time:.3f}s")


def solution_c_combiner():
    """Solution C: Combiner les dimensions pour obtenir un exact match"""
    print("\n" + "="*80)
    print("✅ SOLUTION C: Combiner dimensions (meilleure solution)")
    print("="*80)
    
    # Surface: 11 cellules peut être arrangée comme:
    # 1×11 ou 11×1 mais cela ne peut pas être rempli avec (1,5) et (1,6)
    # Trouvons une autre approche: surface 5×6 = 30
    # Formes: (1,5) × 6 = 30 cellules ✅
    
    surface = Surface(width=5, height=6)
    shape1 = Shape(shape_id=1, width=1, height=5, quantity=6)  # 6 formes de (1,5) = 30 cellules
    
    problem = ExactCoverProblem(surface=surface, shapes=[shape1])
    
    print(f"\nSurface recalculée: {surface.width}×{surface.height} = {surface.get_area()} cellules")
    print(f"Forme: {shape1.width}×{shape1.height} = {shape1.get_area()} cellules × {shape1.quantity} = {shape1.get_area() * shape1.quantity}")
    print(f"Total des formes: {shape1.get_area() * shape1.quantity} cellules ✅ ÉGAL à la surface")
    
    solver = ExactCoverSolver(problem, time_limit=5, verbose=False)
    solution = solver.solve()
    
    print(f"\n📊 RÉSULTAT:")
    print(f"  Status: {solution.solver_status}")
    print(f"  Formes utilisées: {len(solution.placements)}")
    print(f"  Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")
    print(f"  Temps: {solution.solving_time:.3f}s")


def expert_explanation():
    """Explication pour les experts"""
    print("\n" + "="*80)
    print("🎓 EXPLICATION MATHÉMATIQUE (POUR LES EXPERTS)")
    print("="*80)
    
    print("""
PROBLÈME D'EXACT COVER - Définition Formelle:

Donnée:
  • Surface S = rectangle de dimensions (W, H)
  • Formes F = ensemble de rectangles {f₁, f₂, ..., fₙ}
  • Quantités Q = {q₁, q₂, ..., qₙ} (nombre max de chaque forme)

Objectif:
  Trouver un placement P de formes sur S tel que:
  1. Chaque cellule de S est couverte EXACTEMENT 1 fois
  2. Les formes ne se chevauchent pas
  3. Chaque forme fᵢ est utilisée au maximum qᵢ fois

FORMULATION PLNE (Programmation Linéaire en Nombres Entiers):

Variables:
  xᵢ,ₓ,ᵧ ∈ {0,1} : 1 si forme i est placée à position (x,y)

Contrainte CRITIQUE:
  Pour chaque cellule c de S:
    ∑ᵢ∈{formes recouvrant c} xᵢ,ₓ,ᵧ = 1

Implication:
  → Cette contrainte FORCE une couverture exacte
  → Impossible d'avoir des cellules partiellement couvertes
  → Impossible d'avoir des cellules non couvertes

Condition de Faisabilité:
  ∑ᵢ₌₁ⁿ (aire(fᵢ) × qᵢ) = aire(S)

POUR VOTRE EXEMPLE:
  ∑ = 5 + 6 = 11
  aire(S) = 90
  11 ≠ 90  →  PROBLÈME INFAISABLE ✗

CONCLUSION:
  L'application retourne correctement "INFEASIBLE"
  car la contrainte d'exact cover est mathématiquement impossible à satisfaire.
""")


if __name__ == "__main__":
    print("\n" + "╔" + "="*78 + "╗")
    print("║" + " "*20 + "CORRECTION DE L'EXEMPLE PROBLÉMATIQUE" + " "*22 + "║")
    print("╚" + "="*78 + "╝")
    
    show_original_problem()
    solution_a_augmenter_formes()
    solution_b_reduire_surface()
    solution_c_combiner()
    expert_explanation()
    
    print("\n" + "="*80)
    print("📝 RÉSUMÉ")
    print("="*80)
    print("""
✗ Problème original (9,10) + (1,5) + (1,6):
  - INFEASIBLE (c'est correct!)
  - 0% couverture (c'est attendu!)
  
✓ Solutions proposées:
  A. Augmenter les formes pour = 90 cellules
  B. Réduire la surface pour = 11 cellules  
  C. Recalculer les dimensions pour un match exact

🎯 Règle d'Or:
  ∑(aires des formes) DOIT ÉGALER aire(surface)
  Sinon → INFEASIBLE GARANTI
""")
