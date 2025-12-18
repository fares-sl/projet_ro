#!/usr/bin/env python3
"""
AIDE RAPIDE: Corriger un problème INFEASIBLE

Copie ce template et modifie les valeurs!
"""

from src.models.exact_cover_model import ExactCoverProblem, Shape, Surface
from src.solver.exact_cover_solver import ExactCoverSolver


def quick_fix_template():
    """
    Template: Remplissez les valeurs et exécutez!
    """
    
    print("="*70)
    print("🔧 AIDE RAPIDE: Créer un Problème Faisable")
    print("="*70)
    
    # ⚠️ IMPORTANT: Respectez cette équation!
    # surface_area = somme(forme_aire × forme_quantité)
    
    # ÉTAPE 1: Choisir la surface
    surface_width = 10   # ← MODIFIER
    surface_height = 10  # ← MODIFIER
    surface = Surface(width=surface_width, height=surface_height)
    surface_area = surface.get_area()
    
    # ÉTAPE 2: Créer les formes
    # Important: La somme doit égaler surface_area!
    
    shapes = [
        Shape(shape_id=1, width=5, height=2, quantity=2),  # 5×2=10, qty=2 → 20 cellules
        Shape(shape_id=2, width=5, height=4, quantity=1),  # 5×4=20, qty=1 → 20 cellules
        Shape(shape_id=3, width=10, height=6, quantity=1), # 10×6=60, qty=1 → 60 cellules
        # TOTAL: 20 + 20 + 60 = 100 cellules = surface_area ✓
    ]
    
    # Vérifier le total
    total_area = sum(shape.get_area() * shape.quantity for shape in shapes)
    
    print(f"\nSurface: {surface_width}×{surface_height} = {surface_area} cellules")
    print(f"\nFormes:")
    for shape in shapes:
        print(f"  • Forme {shape.shape_id}: {shape.width}×{shape.height} × {shape.quantity} = {shape.get_area() * shape.quantity} cellules")
    
    print(f"\n✓ Total formes: {total_area} cellules")
    
    # Vérifier l'équation
    if total_area == surface_area:
        print(f"✅ ÉQUATION SATISFAITE: {total_area} = {surface_area}")
        is_valid = True
    elif total_area < surface_area:
        print(f"❌ PROBLÈME: {total_area} < {surface_area} (manquent {surface_area - total_area} cellules)")
        is_valid = False
    else:
        print(f"❌ PROBLÈME: {total_area} > {surface_area} (excès de {total_area - surface_area} cellules)")
        is_valid = False
    
    if not is_valid:
        print("\n⚠️ Ce problème sera INFEASIBLE!")
        print("   Action: Ajustez les formes ou la surface pour que total = surface_area")
        return
    
    # Créer et résoudre
    problem = ExactCoverProblem(surface=surface, shapes=shapes)
    
    print(f"\nRésolution...")
    solver = ExactCoverSolver(problem, time_limit=60, verbose=False)
    solution = solver.solve()
    
    print(f"\n✨ RÉSULTAT:")
    print(f"  Status: {solution.solver_status}")
    print(f"  Formes utilisées: {len(solution.placements)}")
    print(f"  Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")
    print(f"  Temps: {solution.solving_time:.3f}s")
    
    if solution.solver_status == "OPTIMAL":
        print(f"\n✅ SUCCÈS! Problème résolu.")
    else:
        print(f"\n⚠️ Status: {solution.solver_status}")
        print(f"   Les formes ne peuvent peut-être pas être arrangées géométriquement")


def example_from_your_case():
    """
    Exemple: Comment corriger votre cas spécifique
    (9,10) + (1,5) + (1,6)
    """
    
    print("\n" + "="*70)
    print("📋 EXEMPLE: Correction de votre cas")
    print("="*70)
    
    # Votre cas original (INFEASIBLE):
    # Surface: 9×10 = 90
    # Formes: 1×5 + 1×6 = 11
    # Problème: 11 ≠ 90
    
    print("\n❌ ORIGINAL (INFEASIBLE):")
    print("   Surface: 9×10 = 90 cellules")
    print("   Formes: (1×5) + (1×6) = 11 cellules")
    print("   Problème: 11 ≠ 90")
    
    # SOLUTION: Adapter les formes pour = 90
    surface = Surface(width=9, height=10)
    shapes = [
        Shape(shape_id=1, width=3, height=10, quantity=3),  # 3×10=30, qty=3 → 90
    ]
    
    total_area = sum(shape.get_area() * shape.quantity for shape in shapes)
    
    print(f"\n✅ CORRIGÉ (FAISABLE):")
    print(f"   Surface: 9×10 = 90 cellules")
    print(f"   Formes: (3×10) × 3 = 90 cellules")
    print(f"   Équation: 90 = 90 ✓")
    
    problem = ExactCoverProblem(surface=surface, shapes=shapes)
    solver = ExactCoverSolver(problem, time_limit=60, verbose=False)
    solution = solver.solve()
    
    print(f"\n📊 RÉSULTAT:")
    print(f"   Status: {solution.solver_status}")
    print(f"   Couverture: {solution.covered_cells}/{solution.total_cells} cellules ({solution.get_coverage_percentage():.1f}%)")


def checklist():
    """
    Checklist: Vérifier avant de soumettre un problème
    """
    
    print("\n" + "="*70)
    print("✅ CHECKLIST: Avant de soumettre")
    print("="*70)
    
    checks = [
        ("Aire surface est calculée", "W × H"),
        ("Aire formes est calculée", "∑(w × h × quantité)"),
        ("Les deux sont égales", "surface = formes"),
        ("Dimensions sont raisonnables", "< 1000×1000"),
        ("Au moins une forme existe", "shapes != []"),
        ("Quantités sont positives", "qty > 0"),
    ]
    
    print("\nVérifications à faire:")
    for i, (check, description) in enumerate(checks, 1):
        print(f"  {i}. ☐ {check}")
        print(f"     {description}")
    
    print("\n💡 TIP:")
    print("   Si tout est OK et status = INFEASIBLE,")
    print("   c'est peut-être un problème géométrique")
    print("   (les formes ne peuvent pas être arrangées)")


if __name__ == "__main__":
    quick_fix_template()
    example_from_your_case()
    checklist()
    
    print("\n" + "="*70)
    print("📚 Pour plus d'aide:")
    print("="*70)
    print("""
  • GUIDE_EXACT_COVER.md → Explication complète
  • test_partial_coverage.py → Tests détaillés
  • solution_exemple_problematique.py → Solutions validées
""")
