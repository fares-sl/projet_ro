#!/bin/bash
# Script d'installation de l'application

echo "======================================"
echo "Installation - Exact Cover Problem Solver"
echo "======================================"
echo ""

# Vérifier Python
echo "1️⃣  Vérification de Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    exit 1
fi
python3 --version

# Créer un environnement virtuel
echo ""
echo "2️⃣  Création de l'environnement virtuel..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Environnement virtuel créé"
else
    echo "✓ Environnement virtuel existant"
fi

# Activer l'environnement
echo ""
echo "3️⃣  Activation de l'environnement..."
source venv/bin/activate
echo "✓ Environnement activé"

# Mettre à jour pip
echo ""
echo "4️⃣  Mise à jour de pip..."
pip install --upgrade pip
echo "✓ pip mis à jour"

# Installer les dépendances
echo ""
echo "5️⃣  Installation des dépendances..."
pip install -r requirements.txt
echo "✓ Dépendances installées"

# Vérifier l'installation
echo ""
echo "6️⃣  Vérification de l'installation..."
python3 -c "import PyQt5; print('✓ PyQt5'); import matplotlib; print('✓ Matplotlib'); import numpy; print('✓ NumPy')"

# Optionnel: Gurobi
echo ""
echo "7️⃣  Gurobi (optionnel)..."
echo "Si vous avez une licence Gurobi, installez avec: pip install gurobipy"

echo ""
echo "======================================"
echo "✓ Installation complète!"
echo "======================================"
echo ""
echo "Pour lancer l'application:"
echo "  python main.py"
echo ""
echo "Pour exécuter la démonstration:"
echo "  python demo.py"
echo ""
echo "Pour lancer les tests:"
echo "  python test_examples.py"
echo ""
