"""
Styles and Themes for the application
"""

# Palette de couleurs
COLORS = {
    "primary": "#2196F3",      # Bleu
    "secondary": "#4CAF50",    # Vert
    "danger": "#f44336",       # Rouge
    "warning": "#ff9800",      # Orange
    "success": "#4CAF50",      # Vert
    "info": "#2196F3",         # Bleu
    "light": "#f5f5f5",        # Gris clair
    "dark": "#333333",         # Gris foncé
}

# Style Qt global
QT_STYLESHEET = """
QMainWindow {
    background-color: #f0f0f0;
}

QGroupBox {
    color: #333;
    border: 2px solid #cccccc;
    border-radius: 5px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: bold;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 3px 0 3px;
}

QPushButton {
    background-color: #4CAF50;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 8px 16px;
    font-weight: bold;
    font-size: 11px;
}

QPushButton:hover {
    background-color: #45a049;
}

QPushButton:pressed {
    background-color: #3d8b40;
}

QPushButton:disabled {
    background-color: #cccccc;
    color: #999999;
}

QPushButton#solveButton {
    background-color: #2196F3;
    padding: 12px;
    font-size: 12px;
}

QPushButton#solveButton:hover {
    background-color: #0b7dda;
}

QLabel {
    color: #333;
}

QLineEdit, QSpinBox, QDoubleSpinBox {
    border: 1px solid #ccc;
    border-radius: 4px;
    padding: 5px;
    background-color: white;
    selection-background-color: #2196F3;
}

QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border: 2px solid #2196F3;
}

QTableWidget {
    border: 1px solid #ccc;
    background-color: white;
    alternate-background-color: #f9f9f9;
    gridline-color: #e0e0e0;
}

QTableWidget::item {
    padding: 5px;
}

QTableWidget::item:selected {
    background-color: #2196F3;
    color: white;
}

QHeaderView::section {
    background-color: #e0e0e0;
    padding: 5px;
    border: 1px solid #ccc;
    font-weight: bold;
}

QComboBox {
    border: 1px solid #ccc;
    border-radius: 4px;
    padding: 5px;
    background-color: white;
}

QComboBox:focus {
    border: 2px solid #2196F3;
}

QComboBox::drop-down {
    border: none;
}

QProgressBar {
    border: 2px solid #cccccc;
    border-radius: 3px;
    text-align: center;
    background-color: #f9f9f9;
}

QProgressBar::chunk {
    background-color: #4CAF50;
    border-radius: 2px;
}

QTextEdit {
    border: 1px solid #ccc;
    border-radius: 4px;
    background-color: white;
    font-family: "Courier New";
}

QTabWidget::pane {
    border: 1px solid #ccc;
}

QTabBar::tab {
    background-color: #e0e0e0;
    padding: 8px 16px;
    border: 1px solid #ccc;
    border-bottom: none;
    margin-right: 2px;
}

QTabBar::tab:selected {
    background-color: white;
    border-bottom: 2px solid #2196F3;
}

QTabBar::tab:hover {
    background-color: #d0d0d0;
}
"""

# Fonts
FONTS = {
    "title": "Arial, 14pt, bold",
    "subtitle": "Arial, 12pt, bold",
    "normal": "Arial, 10pt",
    "small": "Arial, 9pt",
    "mono": "Courier New, 9pt"
}

# Icons (emoji pour simplicité)
ICONS = {
    "solve": "▶️",
    "reset": "🔄",
    "export": "💾",
    "add": "➕",
    "delete": "🗑️",
    "settings": "⚙️",
    "success": "✓",
    "error": "✗",
    "warning": "⚠️",
    "info": "ℹ️"
}

# Messages
MESSAGES = {
    "welcome": "Bienvenue dans le solveur de couverture exacte!",
    "ready": "Prêt à résoudre un problème",
    "solving": "Résolution en cours...",
    "solved": "Résolution terminée avec succès",
    "error": "Une erreur s'est produite",
    "invalid_input": "Les données d'entrée ne sont pas valides",
    "no_solution": "Aucune solution trouvée",
    "solution_saved": "Solution exportée avec succès",
}
