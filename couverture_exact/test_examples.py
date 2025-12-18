"""
Test cases and examples for Exact Cover Problem
"""

from src.models.exact_cover_model import ExactCoverProblem, Surface, Shape
from src.solver.exact_cover_solver import ExactCoverSolver, HeuristicSolver, GUROBI_AVAILABLE
from src.utils.visualization import visualize_solution
import matplotlib.pyplot as plt


def example_1_simple_perfect_cover():
    """
    Exemple 1: Couverture parfaite simple
    Surface: 4x4 (16 cellules)
    Formes: 4 carrés 2x2
    """
    print("\n" + "="*80)
    print("EXEMPLE 1: Couverture parfaite simple (4x4 avec 4 carrés 2x2)")
    print("="*80)
    
    surface = Surface(4, 4)
    shapes = [
        Shape(2, 2, 1, 4)  # 4 carrés 2x2
    ]
    
    problem = ExactCoverProblem(surface, shapes)
    summary = problem.get_problem_summary()
    
    print(f"Surface: {summary['surface']['width']}x{summary['surface']['height']} = {summary['surface_area']} cellules")
    print(f"Formes: {[str(s) for s in shapes]}")
    print(f"Aire totale des formes: {summary['shapes_total_area']}")
    print(f"Réalisable: {summary['is_feasible']}")
    
    if GUROBI_AVAILABLE:
        solver = ExactCoverSolver(problem, time_limit=60, verbose=False)
        solution = solver.solve()
        print(f"\nSolution trouvée: {len(solution.placements)} formes utilisées")
        print(f"Couverture: {solution.get_coverage_percentage():.2f}%")
        print(f"Statut: {solution.solver_status}")
        print(f"Temps de résolution: {solution.solving_time:.2f}s")
        print(f"Solution valide: {solution.is_valid()}")
        
        # Visualiser
        fig = visualize_solution(solution)
        plt.savefig('/home/fares/Desktop/tp_RO/example1_solution.png', dpi=100, bbox_inches='tight')
        plt.close()
        print("Visualisation sauvegardée: example1_solution.png")
    else:
        # Utiliser le solveur heuristique
        solver = HeuristicSolver(problem)
        solution = solver.greedy_solve()
        print(f"\nSolution heuristique: {len(solution.placements)} formes utilisées")
        print(f"Couverture: {solution.get_coverage_percentage():.2f}%")


def example_2_partial_cover():
    """
    Exemple 2: Couverture partielle
    Surface: 5x5 (25 cellules)
    Formes: 2 carrés 3x3 + 1 rectangle 1x2
    """
    print("\n" + "="*80)
    print("EXEMPLE 2: Couverture partielle complexe")
    print("="*80)
    
    surface = Surface(5, 5)
    shapes = [
        Shape(3, 3, 1, 2),  # 2 carrés 3x3
        Shape(1, 2, 2, 3),  # 3 rectangles 1x2
    ]
    
    problem = ExactCoverProblem(surface, shapes)
    summary = problem.get_problem_summary()
    
    print(f"Surface: {summary['surface']['width']}x{summary['surface']['height']} = {summary['surface_area']} cellules")
    print(f"Formes: {[str(s) for s in shapes]}")
    print(f"Aire totale des formes: {summary['shapes_total_area']}")
    print(f"Réalisable: {summary['is_feasible']}")
    
    if GUROBI_AVAILABLE:
        solver = ExactCoverSolver(problem, time_limit=120, verbose=False)
        solution = solver.solve()
        print(f"\nSolution trouvée: {len(solution.placements)} formes utilisées")
        print(f"Couverture: {solution.get_coverage_percentage():.2f}%")
        print(f"Statut: {solution.solver_status}")
        print(f"Temps de résolution: {solution.solving_time:.2f}s")
        
        # Visualiser
        fig = visualize_solution(solution)
        plt.savefig('/home/fares/Desktop/tp_RO/example2_solution.png', dpi=100, bbox_inches='tight')
        plt.close()
        print("Visualisation sauvegardée: example2_solution.png")
    else:
        solver = HeuristicSolver(problem)
        solution = solver.greedy_solve()
        print(f"\nSolution heuristique: {len(solution.placements)} formes utilisées")
        print(f"Couverture: {solution.get_coverage_percentage():.2f}%")


def example_3_complex_puzzle():
    """
    Exemple 3: Puzzle complexe avec plusieurs formes
    Surface: 8x6 (48 cellules)
    Formes: Plusieurs types de rectangles
    """
    print("\n" + "="*80)
    print("EXEMPLE 3: Puzzle complexe avec plusieurs formes")
    print("="*80)
    
    surface = Surface(8, 6)
    shapes = [
        Shape(4, 3, 1, 2),  # 2 rectangles 4x3
        Shape(2, 2, 2, 3),  # 3 carrés 2x2
        Shape(2, 1, 3, 2),  # 2 rectangles 2x1
    ]
    
    problem = ExactCoverProblem(surface, shapes)
    summary = problem.get_problem_summary()
    
    print(f"Surface: {summary['surface']['width']}x{summary['surface']['height']} = {summary['surface_area']} cellules")
    print(f"Formes disponibles:")
    for shape in shapes:
        print(f"  - {shape}")
    print(f"Aire totale des formes: {summary['shapes_total_area']}")
    print(f"Réalisable: {summary['is_feasible']}")
    
    if GUROBI_AVAILABLE:
        solver = ExactCoverSolver(problem, time_limit=300, verbose=False)
        solution = solver.solve()
        print(f"\nSolution trouvée: {len(solution.placements)} formes utilisées")
        print(f"Couverture: {solution.get_coverage_percentage():.2f}%")
        print(f"Statut: {solution.solver_status}")
        print(f"Optimal: {solution.is_optimal}")
        print(f"Temps de résolution: {solution.solving_time:.2f}s")
        
        # Visualiser
        fig = visualize_solution(solution)
        plt.savefig('/home/fares/Desktop/tp_RO/example3_solution.png', dpi=100, bbox_inches='tight')
        plt.close()
        print("Visualisation sauvegardée: example3_solution.png")
    else:
        solver = HeuristicSolver(problem)
        solution = solver.greedy_solve()
        print(f"\nSolution heuristique: {len(solution.placements)} formes utilisées")
        print(f"Couverture: {solution.get_coverage_percentage():.2f}%")


def run_all_examples():
    """Lance tous les exemples"""
    print("\n" + "="*80)
    print("EXACT COVER PROBLEM - SUITE DE TESTS")
    print("="*80)
    
    example_1_simple_perfect_cover()
    example_2_partial_cover()
    example_3_complex_puzzle()
    
    print("\n" + "="*80)
    print("TESTS TERMINÉS")
    print("="*80)


if __name__ == "__main__":
    run_all_examples()
