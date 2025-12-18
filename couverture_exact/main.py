#!/usr/bin/env python3
"""
Exact Cover Problem Solver - Application principale
Point d'entrée de l'application
"""

import sys
import os

# Ajouter le chemin du projet au path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.ui.main_window import main


if __name__ == "__main__":
    main()
