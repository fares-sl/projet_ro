"""
Mathematical Model for Exact Cover Problem (Couverture Exacte)

Description:
Le problème de couverture exacte consiste à couvrir une surface (rectangle) 
en utilisant des formes (rectangles) non chevauchantes de façon exacte.

Variables de décision:
- x_i,j,k: binaire, 1 si la forme k est placée à position (i,j), 0 sinon
- y_i,j: binaire, 1 si la cellule (i,j) est couverte, 0 sinon

Fonction objectif:
Minimiser le nombre de formes utilisées: sum(x_i,j,k)

Contraintes:
1. Couverture exacte: chaque cellule doit être couverte exactement une fois
2. Non-chevauchement: formes ne peuvent pas se chevaucher
3. Intégrité: toutes les variables sont binaires
"""

from dataclasses import dataclass, field
from typing import List, Tuple, Dict
import numpy as np


@dataclass
class Shape:
    """Représente une forme rectangulaire"""
    width: int
    height: int
    shape_id: int
    quantity: int = 1  # Nombre de fois que cette forme peut être utilisée
    
    def get_area(self) -> int:
        """Retourne l'aire de la forme"""
        return self.width * self.height
    
    def get_all_orientations(self) -> List['Shape']:
        """Retourne toutes les orientations possibles de la forme"""
        orientations = [self]
        if self.width != self.height:
            rotated = Shape(self.height, self.width, self.shape_id, self.quantity)
            orientations.append(rotated)
        return orientations
    
    def __repr__(self) -> str:
        return f"Shape(id={self.shape_id}, {self.width}x{self.height}, qty={self.quantity})"


@dataclass
class Surface:
    """Représente la surface à couvrir"""
    width: int
    height: int
    
    def get_area(self) -> int:
        """Retourne l'aire de la surface"""
        return self.width * self.height
    
    def __repr__(self) -> str:
        return f"Surface({self.width}x{self.height})"


@dataclass
class Placement:
    """Représente le placement d'une forme sur la surface"""
    shape: Shape
    x_pos: int  # Position X (colonne)
    y_pos: int  # Position Y (ligne)
    width: int  # Largeur utilisée (peut être différente après rotation)
    height: int  # Hauteur utilisée
    
    def get_cells(self) -> List[Tuple[int, int]]:
        """Retourne les cellules occupées par cette forme"""
        cells = []
        for i in range(self.x_pos, self.x_pos + self.width):
            for j in range(self.y_pos, self.y_pos + self.height):
                cells.append((i, j))
        return cells
    
    def overlaps_with(self, other: 'Placement') -> bool:
        """Vérifie si cette forme chevauche une autre"""
        self_cells = set(self.get_cells())
        other_cells = set(other.get_cells())
        return len(self_cells & other_cells) > 0
    
    def __repr__(self) -> str:
        return f"Placement(Shape={self.shape.shape_id}, pos=({self.x_pos},{self.y_pos}), size={self.width}x{self.height})"


@dataclass
class ExactCoverProblem:
    """Classe principale modélisant le problème de couverture exacte"""
    surface: Surface
    shapes: List[Shape] = field(default_factory=list)
    placements: List[Placement] = field(default_factory=list)
    
    def add_shape(self, shape: Shape) -> None:
        """Ajoute une forme à la liste des formes disponibles"""
        self.shapes.append(shape)
    
    def add_shapes(self, shapes: List[Shape]) -> None:
        """Ajoute plusieurs formes"""
        self.shapes.extend(shapes)
    
    def calculate_total_area(self) -> Tuple[int, int, int]:
        """
        Calcule les aires totales
        Retourne: (surface_area, shapes_total_area, difference)
        """
        surface_area = self.surface.get_area()
        shapes_area = sum(shape.get_area() * shape.quantity for shape in self.shapes)
        difference = surface_area - shapes_area
        return surface_area, shapes_area, difference
    
    def is_feasible(self) -> bool:
        """Vérifie si le problème est réalisable"""
        surface_area = self.surface.get_area()
        shapes_area = sum(shape.get_area() * shape.quantity for shape in self.shapes)
        return shapes_area >= surface_area
    
    def get_problem_summary(self) -> Dict:
        """Retourne un résumé du problème"""
        surface_area, shapes_area, diff = self.calculate_total_area()
        return {
            'surface': self.surface,
            'num_shapes': len(self.shapes),
            'surface_area': surface_area,
            'shapes_total_area': shapes_area,
            'area_difference': diff,
            'is_feasible': self.is_feasible(),
            'shapes': self.shapes
        }
    
    def __repr__(self) -> str:
        return f"ExactCoverProblem(Surface={self.surface}, Shapes={len(self.shapes)})"


@dataclass
class Solution:
    """Représente une solution du problème"""
    problem: ExactCoverProblem
    placements: List[Placement]
    objective_value: int  # Nombre de formes utilisées
    covered_cells: int  # Nombre de cellules couvertes
    total_cells: int  # Nombre total de cellules
    is_optimal: bool = False
    solver_status: str = "Unknown"
    solving_time: float = 0.0
    
    def is_valid(self) -> bool:
        """Vérifie si la solution est valide (pas de chevauchement, couverture exacte)"""
        # Vérifier les chevauchements
        for i, placement1 in enumerate(self.placements):
            for placement2 in self.placements[i+1:]:
                if placement1.overlaps_with(placement2):
                    return False
        
        # Vérifier la couverture exacte
        covered = set()
        for placement in self.placements:
            for cell in placement.get_cells():
                if cell in covered:
                    return False  # Cellule couverte deux fois
                covered.add(cell)
        
        return len(covered) == self.total_cells
    
    def get_coverage_percentage(self) -> float:
        """Retourne le pourcentage de surface couverte"""
        return (self.covered_cells / self.total_cells) * 100 if self.total_cells > 0 else 0
    
    def __repr__(self) -> str:
        return (f"Solution(placements={len(self.placements)}, "
                f"status={self.solver_status}, "
                f"valid={self.is_valid()}, optimal={self.is_optimal})")
