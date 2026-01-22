from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QCheckBox,
                             QPushButton, QLabel, QWidget)
from PyQt5.QtCore import Qt
from PyQt5.uic import loadUi
from pathlib import Path


class RepeatConfigController(QDialog):
    """Controller for repeat configuration dialog"""

    def __init__(self, parent=None, selected_days=None):
        super().__init__(parent)
        self.selected_days = selected_days or []
        self.checkboxes = {}
        self.init_ui()
        self.load_selected_days()

    def init_ui(self):
        """Initialize UI"""
        ui_file = Path("ui_files/repeat_config.ui")

        if ui_file.exists():
            # Load from UI file
            loadUi(str(ui_file), self)
            self.setup_connections()
        else:
            # Create UI manually
            self.setWindowTitle("Pengaturan Repeat")
            self.setFixedSize(400, 400)
            self.setModal(True)

            # Main layout
            layout = QVBoxLayout(self)
            layout.setSpacing(10)
            layout.setContentsMargins(20, 20, 20, 20)

            # Title
            title = QLabel("PENGATURAN REPEAT")
            title.setStyleSheet("""
                QLabel {
                    font-size: 18px;
                    font-weight: bold;
                    color: #2c3e50;
                    padding: 10px;
                }
            """)
            title.setAlignment(Qt.AlignCenter)
            layout.addWidget(title)

            # Subtitle
            subtitle = QLabel("REPEAT CUSTOM")
            subtitle.setStyleSheet("""
                QLabel {
                    font-size: 14px;
                    font-weight: bold;
                    color: #34495e;
                    padding: 5px;
                }
            """)
            layout.addWidget(subtitle)

            # Days checkboxes
            days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

            for day in days:
                cb = QCheckBox(day)
                cb.setStyleSheet("""
                    QCheckBox {
                        font-size: 14px;
                        padding: 8px;
                        color: #2c3e50;
                    }
                    QCheckBox::indicator {
                        width: 20px;
                        height: 20px;
                    }
                """)
                self.checkboxes[day] = cb
                layout.addWidget(cb)

            layout.addStretch()

            # Save button
            self.btn_simpan = QPushButton("Simpan")
            self.btn_simpan.setStyleSheet("""
                QPushButton {
                    background-color: #3498db;
                    color: white;
                    border: none;
                    padding: 12px;
                    border-radius: 5px;
                    font-size: 14px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #2980b9;
                }
                QPushButton:pressed {
                    background-color: #21618c;
                }
            """)
            self.btn_simpan.clicked.connect(self.save_days)
            layout.addWidget(self.btn_simpan)

            # Set dialog style
            self.setStyleSheet("""
                QDialog {
                    background-color: #ecf0f1;
                }
            """)

    def setup_connections(self):
        """Setup signal connections for UI loaded from file"""
        # Find button by object name and connect
        if hasattr(self, 'btn_simpan'):
            self.btn_simpan.clicked.connect(self.save_days)

        # Find checkboxes by object name
        days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
        for day in days:
            checkbox_name = f"checkBox_{day.lower()}"
            if hasattr(self, checkbox_name):
                self.checkboxes[day] = getattr(self, checkbox_name)

    def load_selected_days(self):
        """Load previously selected days"""
        for day, cb in self.checkboxes.items():
            if day in self.selected_days:
                cb.setChecked(True)

    def save_days(self):
        """Save selected days and close dialog"""
        self.selected_days = [
            day for day, cb in self.checkboxes.items()
            if cb.isChecked()
        ]
        self.accept()

    def get_selected_days(self):
        """Get list of selected days"""
        return self.selected_days