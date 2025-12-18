"""
Exact Cover Problem Solver using Gurobi

Formulation PLNE (Programmation Linéaire en Nombres Entiers):

Variables:
- x[i,j,k,w,h] ∈ {0,1}: 1 si forme k de dimension (w,h) est placée à position (i,j)
- y[i,j] ∈ {0,1}: 1 si cellule (i,j) est couverte

Fonction objectif:
Minimiser: sum(x[i,j,k,w,h]) - nombre total de formes utilisées

Contraintes:
1. Couverture exacte: sum(x[i,j,k,w,h]) = nombre de cellules (chaque cellule couverte une fois)
2. Non-chevauchement: formes ne peuvent pas se chevaucher
3. Limites de quantité: chaque forme k peut être utilisée au maximum quantity[k] fois
4. Limites de placement: placement dans les limites de la surface
"""

import time
import numpy as np
from typing import List, Tuple, Dict, Optional
import logging

try:
    import gurobipy as gp
    from gurobipy import GRB
except ImportError:
    raise ImportError(
        "Gurobi is required to use this solver.\n"
        "Please install it using: pip install gurobipy\n"
        "Or download from: https://www.gurobi.com/"
    )

from src.models.exact_cover_model import (
    ExactCoverProblem, Shape, Surface, Placement, Solution
)

logger = logging.getLogger(__name__)


class ExactCoverSolver:
    """Résolveur pour le problème de couverture exacte avec Gurobi"""
    
    def __init__(self, problem: ExactCoverProblem, time_limit: int = 300, verbose: bool = True):
        """
        Initialise le solveur
        
        Args:
            problem: Instance du problème de couverture exacte
            time_limit: Limite de temps en secondes
            verbose: Afficher les logs de Gurobi
        """
        self.problem = problem
        self.time_limit = time_limit
        self.verbose = verbose
        self.model = None
        self.variables = {}
        self.solving_time = 0.0
    
    def _generate_placements(self) -> List[Tuple[Shape, int, int, int, int]]:
        """
        Génère tous les placements possibles pour chaque forme
        
        Returns:
            Liste de tuples (shape, x, y, width, height)
        """
        placements = []
        surface = self.problem.surface
        
        for shape in self.problem.shapes:
            # Considérer toutes les orientations possibles
            orientations = shape.get_all_orientations()
            
            for oriented_shape in orientations:
                # Essayer toutes les positions possibles
                for x in range(surface.width - oriented_shape.width + 1):
                    for y in range(surface.height - oriented_shape.height + 1):
                        placements.append((shape, x, y, oriented_shape.width, oriented_shape.height))
        
        return placements
    
    def _check_overlap(self, p1: Tuple[int, int, int, int], 
                      p2: Tuple[int, int, int, int]) -> bool:
        """Vérifie si deux placements (x1, y1, w1, h1) et (x2, y2, w2, h2) se chevauchent"""
        x1, y1, w1, h1 = p1
        x2, y2, w2, h2 = p2
        return not (x1 + w1 <= x2 or x2 + w2 <= x1 or 
                   y1 + h1 <= y2 or y2 + h2 <= y1)
    
    def solve(self) -> Solution:
        """
        Résout le problème avec Gurobi
        
        Returns:
            Objet Solution contenant les placements optimaux
        """
        start_time = time.time()
        
        try:
            env = gp.Env()
            self.model = gp.Model("ExactCover", env=env)
            
            if not self.verbose:
                self.model.setParam(GRB.Param.OutputFlag, 0)
            
            self.model.setParam(GRB.Param.TimeLimit, self.time_limit)
    
            possible_placements = self._generate_placements()
            
            if not possible_placements:
                logger.error("Aucun placement possible trouvé")
                return self._create_empty_solution(start_time)
            
            logger.info(f"Nombre de placements possibles: {len(possible_placements)}")
            
            placement_vars = {}
            for idx, (shape, x, y, w, h) in enumerate(possible_placements):
                placement_vars[idx] = self.model.addVar(vtype=GRB.BINARY, name=f"x_{idx}")
            
            self.model.update()
            
            self.model.setObjective(
                gp.quicksum(placement_vars[idx] for idx in placement_vars),
                GRB.MINIMIZE
            )
            
            # Contrainte de couverture exacte
            surface_cells = self.problem.surface.width * self.problem.surface.height
            cell_coverage = {}
            
            for cell_idx in range(surface_cells):
                cell_x = cell_idx % self.problem.surface.width
                cell_y = cell_idx // self.problem.surface.width
                cell_coverage[cell_idx] = []
            
            # Pour chaque placement, déterminer les cellules couvertes
            for idx, (shape, x, y, w, h) in enumerate(possible_placements):
                for px in range(x, x + w):
                    for py in range(y, y + h):
                        cell_idx = py * self.problem.surface.width + px
                        cell_coverage[cell_idx].append(placement_vars[idx])
            
            # Ajouter les contraintes de couverture exacte
            # Si une cellule peut être couverte, elle DOIT être couverte par exactement une forme
            # Si une cellule ne peut pas être couverte, elle reste vide (ce n'est pas une solution valide)
            for cell_idx, covering_vars in cell_coverage.items():
                if covering_vars:  # Si la cellule peut être couverte
                    self.model.addConstr(
                        gp.quicksum(covering_vars) == 1,
                        name=f"cover_{cell_idx}"
                    )
            
            # Contrainte de non-chevauchement implicite via la couverture exacte
            # (pas besoin d'ajouter explicitement car la couverture exacte l'impose)
            
            # Contrainte de quantité pour chaque forme
            shape_usage = {shape.shape_id: [] for shape in self.problem.shapes}
            for idx, (shape, x, y, w, h) in enumerate(possible_placements):
                shape_usage[shape.shape_id].append(placement_vars[idx])
            
            for shape in self.problem.shapes:
                if shape.quantity > 0:
                    self.model.addConstr(
                        gp.quicksum(shape_usage[shape.shape_id]) <= shape.quantity,
                        name=f"qty_{shape.shape_id}"
                    )
            
            self.model.optimize()
            
            self.solving_time = time.time() - start_time
            
            # Extraire la solution
            return self._extract_solution(placement_vars, possible_placements, start_time)
        
        except Exception as e:
            logger.error(f"Erreur lors de la résolution: {str(e)}")
            return self._create_empty_solution(start_time)
    
    def _extract_solution(self, placement_vars: Dict, 
                         possible_placements: List,
                         start_time: float) -> Solution:
        """Extrait la solution du modèle Gurobi"""
        
        placements = []
        covered_cells = 0
        
        try:
            # Déterminer le status de résolution
            if self.model.status == GRB.OPTIMAL:
                status = "OPTIMAL"
                is_optimal = True
            elif self.model.status == GRB.TIME_LIMIT:
                status = "TIME_LIMIT"
                is_optimal = False
            elif self.model.status == GRB.SUBOPTIMAL:
                status = "SUBOPTIMAL"
                is_optimal = False
            elif self.model.status == GRB.INFEASIBLE:
                status = "INFEASIBLE"
                is_optimal = False
                logger.error("Le modèle est infaisable: impossible de couvrir complètement la surface")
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
                    if var.X > 0.5:  # Si la variable est sélectionnée
                        shape, x, y, w, h = possible_placements[idx]
                        placement = Placement(shape, x, y, w, h)
                        placements.append(placement)
            
            # Compter les cellules couvertes
            covered = set()
            for placement in placements:
                covered.update(placement.get_cells())
            covered_cells = len(covered)
            
            total_cells = self.problem.surface.get_area()
            
            solution = Solution(
                problem=self.problem,
                placements=placements,
                objective_value=len(placements),
                covered_cells=covered_cells,
                total_cells=total_cells,
                is_optimal=is_optimal,
                solver_status=status,
                solving_time=self.solving_time
            )
            
            logger.info(f"Solution trouvée: {len(placements)} formes, {covered_cells}/{total_cells} cellules, status={status}")
            return solution
        
        except Exception as e:
            logger.error(f"Erreur lors de l'extraction de la solution: {str(e)}")
            return self._create_empty_solution(start_time)
    
    def _create_empty_solution(self, start_time: float, status: str = "ERROR") -> Solution:
        """Crée une solution vide"""
        return Solution(
            problem=self.problem,
            placements=[],
            objective_value=0,
            covered_cells=0,
            total_cells=self.problem.surface.get_area(),
            is_optimal=False,
            solver_status=status,
            solving_time=time.time() - start_time
        )

