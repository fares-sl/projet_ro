"""
Configuration et données d'exemple
"""

import json
from typing import List, Dict


# Exemples de problèmes prédéfinis
EXAMPLE_PROBLEMS = {
    "simple_perfect": {
        "name": "Couverture Parfaite Simple",
        "description": "Surface 4x4 couverte par 4 carrés 2x2",
        "surface": {
            "width": 4,
            "height": 4
        },
        "shapes": [
            {"id": 1, "width": 2, "height": 2, "quantity": 4}
        ]
    },
    
    "partial_cover": {
        "name": "Couverture Partielle",
        "description": "Surface 5x5 avec formes de tailles différentes",
        "surface": {
            "width": 5,
            "height": 5
        },
        "shapes": [
            {"id": 1, "width": 3, "height": 3, "quantity": 2},
            {"id": 2, "width": 1, "height": 2, "quantity": 3}
        ]
    },
    
    "complex_puzzle": {
        "name": "Puzzle Complexe",
        "description": "Surface 8x6 avec plusieurs formes",
        "surface": {
            "width": 8,
            "height": 6
        },
        "shapes": [
            {"id": 1, "width": 4, "height": 3, "quantity": 2},
            {"id": 2, "width": 2, "height": 2, "quantity": 3},
            {"id": 3, "width": 2, "height": 1, "quantity": 2}
        ]
    },
    
    "challenging": {
        "name": "Défi Complexe",
        "description": "Surface 10x10 challenge",
        "surface": {
            "width": 10,
            "height": 10
        },
        "shapes": [
            {"id": 1, "width": 5, "height": 4, "quantity": 2},
            {"id": 2, "width": 3, "height": 3, "quantity": 2},
            {"id": 3, "width": 2, "height": 2, "quantity": 4},
            {"id": 4, "width": 2, "height": 1, "quantity": 5}
        ]
    },
    
    "impossible": {
        "name": "Impossible (Démonstration)",
        "description": "Surface impossible à couvrir exactement",
        "surface": {
            "width": 5,
            "height": 5
        },
        "shapes": [
            {"id": 1, "width": 3, "height": 3, "quantity": 1},
            {"id": 2, "width": 2, "height": 2, "quantity": 1}
        ]
    }
}


def load_example(example_key: str) -> Dict:
    """
    Charge un exemple prédéfini
    
    Args:
        example_key: Clé de l'exemple dans EXAMPLE_PROBLEMS
    
    Returns:
        Dictionnaire avec surface et shapes
    """
    if example_key not in EXAMPLE_PROBLEMS:
        raise ValueError(f"Exemple '{example_key}' non trouvé")
    
    return EXAMPLE_PROBLEMS[example_key].copy()


def get_all_examples() -> List[str]:
    """Retourne la liste de tous les exemples disponibles"""
    return list(EXAMPLE_PROBLEMS.keys())


def get_example_info(example_key: str) -> Dict:
    """Retourne les informations d'un exemple"""
    if example_key not in EXAMPLE_PROBLEMS:
        raise ValueError(f"Exemple '{example_key}' non trouvé")
    
    example = EXAMPLE_PROBLEMS[example_key]
    return {
        "key": example_key,
        "name": example["name"],
        "description": example["description"],
        "surface_area": example["surface"]["width"] * example["surface"]["height"],
        "num_shapes": len(example["shapes"]),
        "total_shape_area": sum(s["width"] * s["height"] * s["quantity"] for s in example["shapes"])
    }


# Configurations par défaut
DEFAULT_SURFACE_WIDTH = 10
DEFAULT_SURFACE_HEIGHT = 10

DEFAULT_SHAPES = [
    {"id": 1, "width": 3, "height": 3, "quantity": 1},
    {"id": 2, "width": 4, "height": 2, "quantity": 2},
    {"id": 3, "width": 2, "height": 2, "quantity": 3},
    {"id": 4, "width": 5, "height": 1, "quantity": 1}
]

SOLVER_CONFIG = {
    "default_time_limit": 300,  # secondes
    "max_time_limit": 3600,  # 1 heure
    "min_time_limit": 1,
    "verbose": True
}

GUI_CONFIG = {
    "window_width": 1400,
    "window_height": 900,
    "default_font_size": 10,
    "table_row_height": 30
}


if __name__ == "__main__":
    # Afficher tous les exemples
    print("Exemples disponibles:")
    print("=" * 80)
    
    for key in get_all_examples():
        info = get_example_info(key)
        print(f"\n{key}: {info['name']}")
        print(f"  Description: {info['description']}")
        print(f"  Surface: {info['surface_area']} cellules")
        print(f"  Formes: {info['num_shapes']} types")
        print(f"  Aire totale formes: {info['total_shape_area']} cellules")
