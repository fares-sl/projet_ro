"""
Main PyQt Application for Exact Cover Problem Solver

L'interface graphique permettra:
1. Saisie structurée des données (surface et formes)
2. Lancement non-bloquant du solveur (avec multithreading)
3. Visualisation graphique de la solution
4. Analyse et interprétation des résultats
"""

import sys
import logging
from typing import Optional
from pathlib import Path

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QSpinBox, QPushButton, QTableWidget, QTableWidgetItem,
    QTabWidget, QMessageBox, QProgressBar, QComboBox, QScrollArea,
    QGroupBox, QFormLayout, QTextEdit, QFileDialog
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, pyqtSlot
from PyQt5.QtGui import QFont, QColor

# Matplotlib backend set in visualization.py

from src.models.exact_cover_model import (
    ExactCoverProblem, Surface, Shape, Solution
)
from src.solver.exact_cover_solver import ExactCoverSolver
from src.utils.visualization import (
    visualize_solution, create_matplotlib_canvas,
    export_solution_to_text, parse_shapes_from_table
)

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SolverThread(QThread):
    """Thread pour exécuter le solveur sans bloquer l'interface"""
    
    # Signaux
    finished = pyqtSignal()
    error = pyqtSignal(str)
    progress = pyqtSignal(str)
    solution_ready = pyqtSignal(Solution)
    
    def __init__(self, problem: ExactCoverProblem, time_limit: int = 300):
        super().__init__()
        self.problem = problem
        self.time_limit = time_limit
        self.solution = None
    
    def run(self):
        """Exécute le solveur"""
        try:
            self.progress.emit("Vérification du problème...")
            
            # Vérifier la faisabilité
            if not self.problem.is_feasible():
                self.error.emit("Problème non réalisable: la surface est plus grande que la somme des formes")
                self.finished.emit()
                return
            
            self.progress.emit("Lancement du solveur Gurobi...")
            
            try:
                solver = ExactCoverSolver(self.problem, time_limit=self.time_limit, verbose=False)
                self.solution = solver.solve()
            except ImportError as e:
                self.error.emit(f"Gurobi not installed: {str(e)}")
                self.finished.emit()
                return
            
            self.progress.emit(f"Résolution terminée: {len(self.solution.placements)} formes utilisées")
            self.solution_ready.emit(self.solution)
            self.finished.emit()
            
        except Exception as e:
            logger.exception(f"Erreur lors de la résolution: {str(e)}")
            self.error.emit(f"Erreur: {str(e)}")
            self.finished.emit()


class ExactCoverGUI(QMainWindow):
    """Interface graphique principale"""
    
    def __init__(self):
        super().__init__()
        self.problem = None
        self.current_solution = None
        self.solver_thread = None
        
        self.setWindowTitle("Exact Cover Problem Solver - RO Application")
        self.setGeometry(100, 100, 1400, 900)
        
        # Style de la fenêtre - Design moderne avec mauve
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f3e8ff;
            }
            
            QGroupBox {
                color: #1e3a5f;
                border: 2px solid #ddd6fe;
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 12px;
                padding-left: 12px;
                padding-right: 12px;
                padding-bottom: 8px;
                font-weight: bold;
                font-size: 11px;
                background-color: #faf5ff;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 5px 0 5px;
                color: #2563eb;
            }
            
            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
                font-size: 10px;
            }
            
            QPushButton:hover {
                background-color: #1d4ed8;
            }
            
            QPushButton:pressed {
                background-color: #1e40af;
            }
            
            QPushButton:disabled {
                background-color: #d1d5db;
                color: #9ca3af;
            }
            
            QLabel {
                color: #374151;
                font-size: 10px;
            }
            
            QSpinBox, QDoubleSpinBox, QLineEdit, QComboBox {
                border: 2px solid #ddd6fe;
                border-radius: 6px;
                padding: 6px 8px;
                background-color: #faf5ff;
                color: #1f2937;
                font-size: 10px;
                selection-background-color: #2563eb;
            }
            
            QSpinBox:focus, QDoubleSpinBox:focus, QLineEdit:focus, QComboBox:focus {
                border: 2px solid #2563eb;
                background-color: #f3e8ff;
            }
            
            QTableWidget {
                border: 2px solid #ddd6fe;
                background-color: #faf5ff;
                alternate-background-color: #f3e8ff;
                gridline-color: #e9d5ff;
            }
            
            QTableWidget::item {
                padding: 5px;
                color: #1f2937;
            }
            
            QTableWidget::item:selected {
                background-color: #2563eb;
                color: white;
            }
            
            QHeaderView::section {
                background-color: #e9d5ff;
                padding: 6px;
                border: 1px solid #ddd6fe;
                font-weight: bold;
                color: #1e3a5f;
                font-size: 10px;
            }
            
            QComboBox::drop-down {
                border: none;
            }
            
            QProgressBar {
                border: 2px solid #ddd6fe;
                border-radius: 5px;
                text-align: center;
                background-color: #faf5ff;
                height: 20px;
            }
            
            QProgressBar::chunk {
                background-color: #10b981;
                border-radius: 3px;
            }
            
            QTextEdit {
                border: 2px solid #ddd6fe;
                border-radius: 6px;
                background-color: #faf5ff;
                color: #1f2937;
                font-family: "Courier New";
                font-size: 9px;
            }
            
            QTabWidget::pane {
                border: 2px solid #ddd6fe;
                background-color: #faf5ff;
            }
            
            QTabBar::tab {
                background-color: #f3e8ff;
                color: #6b7280;
                padding: 8px 16px;
                border: none;
                border-bottom: 3px solid transparent;
                margin-right: 2px;
                font-weight: bold;
                font-size: 10px;
            }
            
            QTabBar::tab:selected {
                background-color: #faf5ff;
                color: #2563eb;
                border-bottom: 3px solid #2563eb;
            }
            
            QTabBar::tab:hover {
                background-color: #e9d5ff;
            }
        """)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout()
        
        # Panneau gauche (Saisie des données)
        left_panel = self._create_left_panel()
        
        # Panneau droit (Résultats et visualisation)
        right_panel = self._create_right_panel()
        
        main_layout.addWidget(left_panel, 1)
        main_layout.addWidget(right_panel, 1)
        
        central_widget.setLayout(main_layout)
    
    def _create_left_panel(self) -> QWidget:
        """Crée le panneau gauche pour la saisie des données"""
        
        panel = QWidget()
        layout = QVBoxLayout()
        
        # ===== Section Surface =====
        surface_group = QGroupBox("Surface à couvrir")
        surface_layout = QFormLayout()
        
        self.surface_width_spinbox = QSpinBox()
        self.surface_width_spinbox.setRange(2, 100)
        self.surface_width_spinbox.setValue(10)
        self.surface_width_spinbox.setFont(QFont("Arial", 10))
        
        self.surface_height_spinbox = QSpinBox()
        self.surface_height_spinbox.setRange(2, 100)
        self.surface_height_spinbox.setValue(10)
        self.surface_height_spinbox.setFont(QFont("Arial", 10))
        
        surface_layout.addRow("Largeur (X):", self.surface_width_spinbox)
        surface_layout.addRow("Hauteur (Y):", self.surface_height_spinbox)
        surface_group.setLayout(surface_layout)
        layout.addWidget(surface_group)
        
        # ===== Section Formes =====
        shapes_group = QGroupBox("Formes disponibles")
        shapes_layout = QVBoxLayout()
        
        # Table pour les formes
        self.shapes_table = QTableWidget()
        self.shapes_table.setColumnCount(4)
        self.shapes_table.setHorizontalHeaderLabels(["ID", "Largeur", "Hauteur", "Quantité"])
        self.shapes_table.setRowCount(5)
        
        # Remplir avec des données par défaut
        default_shapes = [
            (1, 3, 3, 1),
            (2, 4, 2, 2),
            (3, 2, 2, 3),
            (4, 5, 1, 1),
        ]
        
        for row, (shape_id, width, height, qty) in enumerate(default_shapes):
            self.shapes_table.setItem(row, 0, QTableWidgetItem(str(shape_id)))
            self.shapes_table.setItem(row, 1, QTableWidgetItem(str(width)))
            self.shapes_table.setItem(row, 2, QTableWidgetItem(str(height)))
            self.shapes_table.setItem(row, 3, QTableWidgetItem(str(qty)))
        
        self.shapes_table.resizeColumnsToContents()
        shapes_layout.addWidget(QLabel("Tableau des formes:"))
        shapes_layout.addWidget(self.shapes_table)
        
        # Boutons pour ajouter/supprimer des formes
        table_buttons_layout = QHBoxLayout()
        add_shape_btn = QPushButton("Ajouter une forme")
        add_shape_btn.clicked.connect(self._add_shape_row)
        delete_shape_btn = QPushButton("Supprimer dernière")
        delete_shape_btn.clicked.connect(self._delete_shape_row)
        table_buttons_layout.addWidget(add_shape_btn)
        table_buttons_layout.addWidget(delete_shape_btn)
        shapes_layout.addLayout(table_buttons_layout)
        
        shapes_group.setLayout(shapes_layout)
        layout.addWidget(shapes_group, 2)
        
        # ===== Section Paramètres du solveur =====
        solver_group = QGroupBox("Paramètres du solveur")
        solver_layout = QFormLayout()
        
        solver_label = QLabel("Solveur: Gurobi PLNE (seul disponible)")
        solver_label.setStyleSheet("font-weight: bold; color: #2563eb;")
        
        self.time_limit_spinbox = QSpinBox()
        self.time_limit_spinbox.setRange(1, 3600)
        self.time_limit_spinbox.setValue(300)
        self.time_limit_spinbox.setSuffix(" s")
        
        solver_layout.addRow(solver_label)
        solver_layout.addRow("Limite de temps:", self.time_limit_spinbox)
        solver_group.setLayout(solver_layout)
        layout.addWidget(solver_group)
        
        # ===== Boutons d'action =====
        action_layout = QVBoxLayout()
        
        self.solve_button = QPushButton("Resoudre le probleme")
        self.solve_button.setFont(QFont("Arial", 11, QFont.Bold))
        self.solve_button.setMinimumHeight(45)
        self.solve_button.setStyleSheet("""
            QPushButton {
                background-color: #10b981;
                color: white;
                padding: 12px;
                font-size: 12px;
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #059669;
            }
            QPushButton:pressed {
                background-color: #047857;
            }
            QPushButton:disabled {
                background-color: #d1d5db;
                color: #9ca3af;
            }
        """)
        self.solve_button.clicked.connect(self._on_solve_clicked)
        
        self.reset_button = QPushButton("Reinitialiser")
        self.reset_button.setMinimumHeight(35)
        self.reset_button.setStyleSheet("""
            QPushButton {
                background-color: #6366f1;
                color: white;
                padding: 8px;
                font-size: 11px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #4f46e5;
            }
            QPushButton:pressed {
                background-color: #4338ca;
            }
        """)
        self.reset_button.clicked.connect(self._reset_form)
        
        self.export_button = QPushButton("Exporter la solution")
        self.export_button.setMinimumHeight(35)
        self.export_button.setStyleSheet("""
            QPushButton {
                background-color: #f59e0b;
                color: white;
                padding: 8px;
                font-size: 11px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #d97706;
            }
            QPushButton:pressed {
                background-color: #b45309;
            }
            QPushButton:disabled {
                background-color: #d1d5db;
                color: #9ca3af;
            }
        """)
        self.export_button.clicked.connect(self._export_solution)
        self.export_button.setEnabled(False)
        
        action_layout.addWidget(self.solve_button)
        action_layout.addWidget(self.reset_button)
        action_layout.addWidget(self.export_button)
        layout.addLayout(action_layout)
        
        # ===== Barre de progression =====
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setMinimumHeight(25)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #e0e8f0;
                border-radius: 5px;
                text-align: center;
                background-color: #f9fafb;
                color: #1f2937;
                font-weight: bold;
            }
            QProgressBar::chunk {
                background-color: #10b981;
                border-radius: 3px;
            }
        """)
        layout.addWidget(self.progress_bar)
        
        layout.addStretch()
        panel.setLayout(layout)
        return panel
    
    def _create_right_panel(self) -> QWidget:
        """Crée le panneau droit pour l'affichage des résultats"""
        
        panel = QWidget()
        layout = QVBoxLayout()
        
        # Onglets pour résultats et visualisation
        self.tabs = QTabWidget()
        
        # Onglet 1: Visualisation graphique
        self.canvas_container = QWidget()
        self.canvas_layout = QVBoxLayout()
        self.canvas_container.setLayout(self.canvas_layout)
        self.tabs.addTab(self.canvas_container, "Visualisation")
        
        # Onglet 2: Détails de la solution
        self.details_text = QTextEdit()
        self.details_text.setReadOnly(True)
        self.details_text.setFont(QFont("Courier New", 9))
        self.tabs.addTab(self.details_text, "Détails")
        
        # Onglet 3: Logs
        self.logs_text = QTextEdit()
        self.logs_text.setReadOnly(True)
        self.logs_text.setFont(QFont("Courier New", 8))
        self.tabs.addTab(self.logs_text, "Logs")
        
        layout.addWidget(self.tabs)
        
        # Message d'état - Style amélioré
        self.status_label = QLabel("✨ Prêt à résoudre un problème")
        self.status_label.setStyleSheet("""
            color: #10b981;
            font-style: italic;
            font-weight: bold;
            font-size: 11px;
            padding: 8px;
            background-color: #f0fdf4;
            border-radius: 6px;
            border-left: 4px solid #10b981;
        """)
        layout.addWidget(self.status_label)
        
        panel.setLayout(layout)
        return panel
    
    def _add_shape_row(self):
        """Ajoute une nouvelle ligne au tableau des formes"""
        row_count = self.shapes_table.rowCount()
        self.shapes_table.insertRow(row_count)
        
        # Remplir avec des valeurs par défaut
        self.shapes_table.setItem(row_count, 0, QTableWidgetItem(str(row_count)))
        self.shapes_table.setItem(row_count, 1, QTableWidgetItem("2"))
        self.shapes_table.setItem(row_count, 2, QTableWidgetItem("2"))
        self.shapes_table.setItem(row_count, 3, QTableWidgetItem("1"))
    
    def _delete_shape_row(self):
        """Supprime la dernière ligne du tableau"""
        row_count = self.shapes_table.rowCount()
        if row_count > 0:
            self.shapes_table.removeRow(row_count - 1)
    
    def _reset_form(self):
        """Réinitialise le formulaire"""
        self.surface_width_spinbox.setValue(10)
        self.surface_height_spinbox.setValue(10)
        self.shapes_table.setRowCount(4)
        self.current_solution = None
        self.export_button.setEnabled(False)
        self.status_label.setText("Formulaire réinitialisé")
        self._clear_canvas()
        self.details_text.clear()
        self.logs_text.clear()
    
    def _on_solve_clicked(self):
        """Gère le clic sur le bouton Résoudre"""
        
        # Créer le problème
        try:
            # Lire les données de la surface
            width = self.surface_width_spinbox.value()
            height = self.surface_height_spinbox.value()
            surface = Surface(width, height)
            
            # Lire les données des formes
            shapes = []
            for row in range(self.shapes_table.rowCount()):
                try:
                    shape_id = int(self.shapes_table.item(row, 0).text() or 0)
                    w = int(self.shapes_table.item(row, 1).text() or 0)
                    h = int(self.shapes_table.item(row, 2).text() or 0)
                    qty = int(self.shapes_table.item(row, 3).text() or 0)
                    
                    if shape_id > 0 and w > 0 and h > 0 and qty > 0:
                        shapes.append(Shape(w, h, shape_id, qty))
                except (ValueError, AttributeError):
                    continue
            
            if not shapes:
                QMessageBox.warning(self, "Erreur", "Veuillez ajouter au moins une forme valide")
                return
            
            # Créer le problème
            self.problem = ExactCoverProblem(surface, shapes)
            summary = self.problem.get_problem_summary()
            
            # Afficher le résumé du problème
            summary_text = f"""
Résumé du problème:
  Surface: {width}x{height} = {summary['surface_area']} cellules
  Formes disponibles: {len(shapes)}
  Total des formes: {sum(s.quantity for s in shapes)} pièces
  Aire totale des formes: {summary['shapes_total_area']} cellules
  Différence: {summary['area_difference']} cellules
  Réalisable: {'Oui' if summary['is_feasible'] else 'Non'}
"""
            self._log_message(summary_text)
            
            if not summary['is_feasible']:
                QMessageBox.warning(
                    self, "Problème non réalisable",
                    "L'aire totale des formes est insuffisante pour couvrir la surface."
                )
                return
            
            # Lancer le solveur dans un thread
            self._launch_solver()
        
        except Exception as e:
            logger.exception(f"Erreur lors de la création du problème: {str(e)}")
            QMessageBox.critical(self, "Erreur", f"Erreur: {str(e)}")
    
    def _launch_solver(self):
        """Lance le solveur dans un thread séparé"""
        
        self.solve_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #cccccc;
                border-radius: 3px;
                text-align: center;
                animation: pulse 1s infinite;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
            }
        """)
        
        # Créer et lancer le thread du solveur
        time_limit = self.time_limit_spinbox.value()
        
        self.solver_thread = SolverThread(self.problem, time_limit)
        self.solver_thread.progress.connect(self._on_progress)
        self.solver_thread.error.connect(self._on_error)
        self.solver_thread.solution_ready.connect(self._on_solution_ready)
        self.solver_thread.finished.connect(self._on_solver_finished)
        
        self.status_label.setText("Résolution en cours...")
        self.solver_thread.start()
    
    @pyqtSlot(str)
    def _on_progress(self, message: str):
        """Gère les mises à jour de progression"""
        self._log_message(f"[Solveur] {message}")
        self.status_label.setText(message)
    
    @pyqtSlot(str)
    def _on_error(self, error_message: str):
        """Gère les erreurs du solveur"""
        logger.error(error_message)
        self._log_message(f"[ERREUR] {error_message}")
        QMessageBox.critical(self, "Erreur de résolution", error_message)
        self.status_label.setText("Erreur lors de la résolution")
    
    @pyqtSlot(Solution)
    def _on_solution_ready(self, solution: Solution):
        """Gère l'arrivée de la solution"""
        self.current_solution = solution
        
        # Afficher la solution
        self._display_solution(solution)
        self.export_button.setEnabled(True)
        
        # Log
        self._log_message("\n" + export_solution_to_text(solution))
    
    def _on_solver_finished(self):
        """Gère la fin de la résolution"""
        self.solve_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("Résolution terminée")
    
    def _display_solution(self, solution: Solution):
        """Affiche la solution dans le GUI"""
        
        # Visualisation graphique
        self._clear_canvas()
        canvas = create_matplotlib_canvas(solution)
        self.canvas_layout.addWidget(canvas)
        
        # Détails
        details_text = export_solution_to_text(solution)
        self.details_text.setText(details_text)
        
        # Tabs actif sur visualisation
        self.tabs.setCurrentIndex(0)
    
    def _clear_canvas(self):
        """Efface le canvas"""
        while self.canvas_layout.count():
            widget = self.canvas_layout.takeAt(0).widget()
            if widget:
                widget.deleteLater()
    
    def _log_message(self, message: str):
        """Ajoute un message aux logs"""
        self.logs_text.append(message)
        # Scroll vers le bas
        scrollbar = self.logs_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
    
    def _export_solution(self):
        """Exporte la solution dans un fichier"""
        
        if not self.current_solution:
            QMessageBox.warning(self, "Erreur", "Aucune solution à exporter")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Exporter la solution",
            "",
            "Fichiers texte (*.txt);;Fichiers CSV (*.csv)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(export_solution_to_text(self.current_solution))
                
                QMessageBox.information(self, "Succès", f"Solution exportée dans {file_path}")
                self._log_message(f"Solution exportée: {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Erreur lors de l'export: {str(e)}")


def main():
    """Fonction principale"""
    app = QApplication(sys.argv)
    window = ExactCoverGUI()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
