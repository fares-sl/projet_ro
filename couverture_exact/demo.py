#!/usr/bin/env python3
"""
Demonstration du solveur Gurobi - Exact Cover Problem
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.models.exact_cover_model import ExactCoverProblem, Surface, Shape
from src.solver.exact_cover_solver import ExactCoverSolver
import time


def print_solution(solution):
    """Affiche les resultats d'une solution"""
    print("\n" + "="*80)
    print("EXACT COVER PROBLEM SOLUTION")
    print("="*80)
    
    print("\nPROBLEM SUMMARY:")
    print(f"  Surface: {solution.problem.surface.width}x{solution.problem.surface.height}")
    print(f"  Total cells: {solution.total_cells}")
    print(f"  Number of shapes available: {len(solution.problem.shapes)}")
    
    print("\nSOLUTION DETAILS:")
    print(f"  Number of shapes used: {len(solution.placements)}")
    print(f"  Cells covered: {solution.covered_cells}/{solution.total_cells}")
    print(f"  Coverage percentage: {solution.get_coverage_percentage():.2f}%")
    print(f"  Solver status: {solution.solver_status}")
    print(f"  Is optimal: {solution.is_optimal}")
    print(f"  Solving time: {solution.solving_time:.2f} seconds")
    print(f"  Valid solution: {solution.is_valid()}")
    
    if solution.placements:
        print("\nPLACEMENTS:")
        for i, placement in enumerate(solution.placements, 1):
            print(f"\n  {i}. Shape {placement.shape.shape_id}")
            print(f"     Position: ({placement.x_pos}, {placement.y_pos})")
            print(f"     Size: {placement.width}x{placement.height}")
            print(f"     Cells covered: {len(placement.get_cells())}")
    
    print("\n" + "="*80)


def demo_1():
    """Demo 1: Probleme simple et realisable"""
    print("\n" + "="*80)
    print("DEMO 1: Simple problem - 10x10 surface with 2 large shapes")
    print("="*80)
    
    surface = Surface(10, 10)
    shapes = [
        Shape(10, 9, 1, 1),
        Shape(10, 1, 2, 1)
    ]
    problem = ExactCoverProblem(surface, shapes)
    
    summary = problem.get_problem_summary()
    print(f"\nResume du probleme:")
    print(f"  Surface: {summary['surface'].width}x{summary['surface'].height} = {summary['surface_area']} cellules")
    print(f"  Formes disponibles: {len(shapes)}")
    total = sum(s.get_area() * s.quantity for s in shapes)
    print(f"  Total des formes: {sum(s.quantity for s in shapes)} pieces")
    print(f"  Aire totale des formes: {total} cellules")
    print(f"  Difference: {summary['surface_area'] - total} cellules")
    print(f"  Realisable: {'Oui' if summary['is_feasible'] else 'Non'}")
    
    print(f"\n[Solveur] Verification du probleme...")
    print(f"[Solveur] Lancement du solveur Gurobi...")
    
    solver = ExactCoverSolver(problem, time_limit=60, verbose=False)
    solution = solver.solve()
    
    print(f"[Solveur] Resolution terminee: {len(solution.placements)} formes utilisees")
    
    print_solution(solution)


def demo_2():
    """Demo 2: Probleme avec plusieurs orientations"""
    print("\n" + "="*80)
    print("DEMO 2: Problem with rotations - 10x10 surface")
    print("="*80)
    
    surface = Surface(10, 10)
    shapes = [
        Shape(5, 5, 1, 1),
        Shape(5, 5, 2, 1),
        Shape(1, 10, 3, 2)
    ]
    problem = ExactCoverProblem(surface, shapes)
    
    summary = problem.get_problem_summary()
    print(f"\nResume du probleme:")
    print(f"  Surface: {summary['surface'].width}x{summary['surface'].height} = {summary['surface_area']} cellules")
    print(f"  Formes disponibles: {len(shapes)}")
    total = sum(s.get_area() * s.quantity for s in shapes)
    print(f"  Total des formes: {sum(s.quantity for s in shapes)} pieces")
    print(f"  Aire totale des formes: {total} cellules")
    print(f"  Difference: {summary['surface_area'] - total} cellules")
    print(f"  Realisable: {'Oui' if summary['is_feasible'] else 'Non'}")
    
    print(f"\n[Solveur] Verification du probleme...")
    print(f"[Solveur] Lancement du solveur Gurobi...")
    
    solver = ExactCoverSolver(problem, time_limit=60, verbose=False)
    solution = solver.solve()
    
    print(f"[Solveur] Resolution terminee: {len(solution.placements)} formes utilisees")
    
    print_solution(solution)


def demo_3():
    """Demo 3: Probleme infaisable"""
    print("\n" + "="*80)
    print("DEMO 3: Infeasible problem - not enough total area")
    print("="*80)
    
    surface = Surface(10, 10)
    shapes = [
        Shape(5, 5, 1, 1),
        Shape(3, 3, 2, 1)
    ]
    problem = ExactCoverProblem(surface, shapes)
    
    summary = problem.get_problem_summary()
    print(f"\nResume du probleme:")
    print(f"  Surface: {summary['surface'].width}x{summary['surface'].height} = {summary['surface_area']} cellules")
    print(f"  Formes disponibles: {len(shapes)}")
    total = sum(s.get_area() * s.quantity for s in shapes)
    print(f"  Total des formes: {sum(s.quantity for s in shapes)} pieces")
    print(f"  Aire totale des formes: {total} cellules")
    print(f"  Difference: {summary['surface_area'] - total} cellules")
    print(f"  Realisable: {'Oui' if summary['is_feasible'] else 'Non'}")
    
    if not summary['is_feasible']:
        print(f"\nCe probleme est NON REALISABLE (pas assez de formes)")
        return
    
    print(f"\n[Solveur] Verification du probleme...")
    print(f"[Solveur] Lancement du solveur Gurobi...")
    
    solver = ExactCoverSolver(problem, time_limit=60, verbose=False)
    solution = solver.solve()
    
    print(f"[Solveur] Resolution terminee: {len(solution.placements)} formes utilisees")
    
    print_solution(solution)


def demo_4():
    """Demo 4: Probleme parfait"""
    print("\n" + "="*80)
    print("DEMO 4: Perfect fit problem - 4x4 with 4 squares 2x2")
    print("="*80)
    
    surface = Surface(4, 4)
    shapes = [
        Shape(2, 2, 1, 4)
    ]
    problem = ExactCoverProblem(surface, shapes)
    
    summary = problem.get_problem_summary()
    print(f"\nResume du probleme:")
    print(f"  Surface: {summary['surface'].width}x{summary['surface'].height} = {summary['surface_area']} cellules")
    print(f"  Formes disponibles: {len(shapes)}")
    total = sum(s.get_area() * s.quantity for s in shapes)
    print(f"  Total des formes: {sum(s.quantity for s in shapes)} pieces")
    print(f"  Aire totale des formes: {total} cellules")
    print(f"  Difference: {summary['surface_area'] - total} cellules")
    print(f"  Realisable: {'Oui' if summary['is_feasible'] else 'Non'}")
    
    print(f"\n[Solveur] Verification du probleme...")
    print(f"[Solveur] Lancement du solveur Gurobi...")
    
    solver = ExactCoverSolver(problem, time_limit=60, verbose=False)
    solution = solver.solve()
    
    print(f"[Solveur] Resolution terminee: {len(solution.placements)} formes utilisees")
    
    print_solution(solution)


if __name__ == "__main__":
    print("\n" + "="*80)
    print("DEMONSTRATION: GUROBI EXACT COVER PROBLEM SOLVER")
    print("="*80)
    
    try:
        demo_1()
        demo_2()
        demo_3()
        demo_4()
        
        print("\n" + "="*80)
        print("DEMONSTRATION COMPLETED SUCCESSFULLY")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
