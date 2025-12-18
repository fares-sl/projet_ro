"""
Utility functions for visualization and data handling
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from typing import List, Tuple
import random

from src.models.exact_cover_model import Solution, Placement


def create_colors(n: int) -> List[Tuple[float, float, float]]:
    """Génère n couleurs distinctes"""
    colors = []
    for i in range(n):
        hue = i / n
        # Utiliser HSV pour générer des couleurs distinctes
        rgb = plt.cm.hsv(hue)[:3]
        colors.append(rgb)
    return colors


def visualize_solution(solution: Solution, figsize: Tuple[int, int] = (10, 8)) -> Figure:
    """
    Crée une visualisation de la solution
    
    Args:
        solution: Objet Solution
        figsize: Taille de la figure
    
    Returns:
        Figure matplotlib
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Dimensions de la surface
    width = solution.problem.surface.width
    height = solution.problem.surface.height
    
    # Fond blanc
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect('equal')
    ax.invert_yaxis()  # Pour que (0,0) soit en haut à gauche
    
    # Grille
    for i in range(width + 1):
        ax.axvline(x=i, color='gray', linewidth=0.5, alpha=0.3)
    for j in range(height + 1):
        ax.axhline(y=j, color='gray', linewidth=0.5, alpha=0.3)
    
    # Générer les couleurs
    colors = create_colors(len(solution.placements))
    
    # Dessiner les formes
    for idx, placement in enumerate(solution.placements):
        color = colors[idx]
        rect = patches.Rectangle(
            (placement.x_pos, placement.y_pos),
            placement.width,
            placement.height,
            linewidth=2,
            edgecolor='black',
            facecolor=color,
            alpha=0.7
        )
        ax.add_patch(rect)
        
        # Ajouter le label
        center_x = placement.x_pos + placement.width / 2
        center_y = placement.y_pos + placement.height / 2
        ax.text(
            center_x, center_y,
            f"Shape {placement.shape.shape_id}\n{placement.width}x{placement.height}",
            ha='center', va='center',
            fontsize=8, fontweight='bold'
        )
    
    # Cellules non couvertes (si pas de couverture exacte)
    if solution.covered_cells < solution.total_cells:
        covered = set()
        for placement in solution.placements:
            covered.update(placement.get_cells())
        
        for x in range(width):
            for y in range(height):
                if (x, y) not in covered:
                    rect = patches.Rectangle(
                        (x, y), 1, 1,
                        linewidth=0.5,
                        edgecolor='red',
                        facecolor='red',
                        alpha=0.2
                    )
                    ax.add_patch(rect)
    
    ax.set_xlabel('X (colonnes)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Y (lignes)', fontsize=12, fontweight='bold')
    ax.set_title(
        f"Solution: {len(solution.placements)} formes | "
        f"Statut: {solution.solver_status}",
        fontsize=14,
        fontweight='bold'
    )
    
    fig.tight_layout()
    return fig


def create_matplotlib_canvas(solution: Solution) -> FigureCanvas:
    """
    Crée un canvas FigureCanvas pour intégration dans PyQt
    
    Args:
        solution: Objet Solution
    
    Returns:
        FigureCanvas matplotlib
    """
    fig = visualize_solution(solution, figsize=(8, 8))
    canvas = FigureCanvas(fig)
    return canvas


def export_solution_to_text(solution: Solution) -> str:
    """Exporte la solution en texte"""
    
    # Déterminer le statut de couverture
    coverage_status = "NOT COVERED (INFEASIBLE)" if solution.solver_status == "INFEASIBLE" else "FULLY COVERED (OPTIMAL)"
    
    text = f"""
================================================================================
                        EXACT COVER PROBLEM SOLUTION
================================================================================

PROBLEM SUMMARY:
  Surface: {solution.problem.surface.width}x{solution.problem.surface.height}
  Total cells: {solution.total_cells}
  Number of shapes available: {len(solution.problem.shapes)}

SOLUTION DETAILS:
  Number of shapes used: {len(solution.placements)}
  Coverage status: {coverage_status}
  Solver status: {solution.solver_status}
  Is optimal: {solution.is_optimal}
  Solving time: {solution.solving_time:.2f} seconds
  Valid solution: {solution.is_valid()}

PLACEMENTS:
"""
    
    for idx, placement in enumerate(solution.placements, 1):
        text += f"\n  {idx}. Shape {placement.shape.shape_id}\n"
        text += f"     Position: ({placement.x_pos}, {placement.y_pos})\n"
        text += f"     Size: {placement.width}x{placement.height}\n"
        text += f"     Cells covered: {len(placement.get_cells())}\n"
    
    text += "\n" + "="*80 + "\n"
    
    return text


def parse_shapes_from_table(table_data: List[List[str]]) -> List:
    """Parse les données du tableau pour créer les formes"""
    from src.models.exact_cover_model import Shape
    
    shapes = []
    for row_idx, row in enumerate(table_data):
        try:
            shape_id = int(row[0])
            width = int(row[1])
            height = int(row[2])
            quantity = int(row[3]) if len(row) > 3 else 1
            
            shape = Shape(
                width=width,
                height=height,
                shape_id=shape_id,
                quantity=quantity
            )
            shapes.append(shape)
        except (ValueError, IndexError):
            continue
    
    return shapes
