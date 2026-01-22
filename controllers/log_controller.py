from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QTableWidget,
                             QTableWidgetItem, QHeaderView, QWidget)
from PyQt5.QtCore import Qt
from PyQt5.uic import loadUi
from pathlib import Path
import json
from datetime import datetime


class LogController(QDialog):
    """Controller for alarm log display"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.log_file = Path("data/alarm_logs.json")
        self.current_filter = "all"  # all, triggered, active, disabled
        self.init_ui()
        self.load_logs()

    def init_ui(self):
        """Initialize UI"""
        ui_file = Path("ui_files/log_window.ui")

        if ui_file.exists():
            loadUi(str(ui_file), self)
            self.setup_connections()
        else:
            # Create UI manually
            self.setWindowTitle("Log Alarm")
            self.setFixedSize(650, 500)
            self.setModal(True)

            # Main layout
            layout = QVBoxLayout(self)
            layout.setSpacing(15)
            layout.setContentsMargins(20, 20, 20, 20)

            # Title
            title = QLabel("LOG ALARM")
            title.setStyleSheet("""
                QLabel {
                    font-size: 20px;
                    font-weight: bold;
                    color: #2c3e50;
                    padding: 10px;
                }
            """)
            title.setAlignment(Qt.AlignCenter)
            layout.addWidget(title)

            # Filter buttons
            filter_layout = QHBoxLayout()
            filter_layout.setSpacing(10)

            button_style = """
                QPushButton {
                    background-color: #34495e;
                    color: white;
                    border: none;
                    padding: 10px 20px;
                    border-radius: 5px;
                    font-size: 12px;
                    font-weight: bold;
                    min-width: 100px;
                }
                QPushButton:hover {
                    background-color: #4a6278;
                }
                QPushButton:pressed {
                    background-color: #2c3e50;
                }
                QPushButton:checked {
                    background-color: #3498db;
                }
            """

            self.btn_berbunyi = QPushButton("Berbunyi")
            self.btn_berbunyi.setCheckable(True)
            self.btn_berbunyi.setStyleSheet(button_style)
            self.btn_berbunyi.clicked.connect(lambda: self.filter_logs("triggered"))

            self.btn_aktif = QPushButton("Aktif")
            self.btn_aktif.setCheckable(True)
            self.btn_aktif.setStyleSheet(button_style)
            self.btn_aktif.clicked.connect(lambda: self.filter_logs("active"))

            self.btn_dimatikan = QPushButton("Dimatikan")
            self.btn_dimatikan.setCheckable(True)
            self.btn_dimatikan.setStyleSheet(button_style)
            self.btn_dimatikan.clicked.connect(lambda: self.filter_logs("disabled"))

            filter_layout.addWidget(self.btn_berbunyi)
            filter_layout.addWidget(self.btn_aktif)
            filter_layout.addWidget(self.btn_dimatikan)
            filter_layout.addStretch()

            layout.addLayout(filter_layout)

            # Table
            self.tableWidget = QTableWidget()
            self.tableWidget.setColumnCount(4)
            self.tableWidget.setHorizontalHeaderLabels([
                "Tanggal", "Waktu", "Nama Alarm", "Status"
            ])

            # Set table style
            self.tableWidget.setStyleSheet("""
                QTableWidget {
                    background-color: white;
                    border: 2px solid #bdc3c7;
                    border-radius: 5px;
                    gridline-color: #ecf0f1;
                }
                QTableWidget::item {
                    padding: 8px;
                }
                QHeaderView::section {
                    background-color: #34495e;
                    color: white;
                    padding: 10px;
                    border: none;
                    font-weight: bold;
                }
            """)

            # Set column widths
            header = self.tableWidget.horizontalHeader()
            header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
            header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
            header.setSectionResizeMode(2, QHeaderView.Stretch)
            header.setSectionResizeMode(3, QHeaderView.ResizeToContents)

            layout.addWidget(self.tableWidget)

            # Bottom buttons
            bottom_layout = QHBoxLayout()

            self.btn_hapus = QPushButton("Hapus Log")
            self.btn_hapus.setStyleSheet("""
                QPushButton {
                    background-color: #e74c3c;
                    color: white;
                    border: none;
                    padding: 12px 30px;
                    border-radius: 5px;
                    font-size: 14px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #c0392b;
                }
                QPushButton:pressed {
                    background-color: #a93226;
                }
            """)
            self.btn_hapus.clicked.connect(self.clear_logs)

            self.btn_tutup = QPushButton("Tutup")
            self.btn_tutup.setStyleSheet("""
                QPushButton {
                    background-color: #95a5a6;
                    color: white;
                    border: none;
                    padding: 12px 30px;
                    border-radius: 5px;
                    font-size: 14px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #7f8c8d;
                }
                QPushButton:pressed {
                    background-color: #707b7c;
                }
            """)
            self.btn_tutup.clicked.connect(self.accept)

            bottom_layout.addStretch()
            bottom_layout.addWidget(self.btn_hapus)
            bottom_layout.addWidget(self.btn_tutup)

            layout.addLayout(bottom_layout)

            # Set dialog style
            self.setStyleSheet("""
                QDialog {
                    background-color: #ecf0f1;
                }
            """)

    def setup_connections(self):
        """Setup signal connections for UI loaded from file"""
        if hasattr(self, 'btn_berbunyi'):
            self.btn_berbunyi.clicked.connect(lambda: self.filter_logs("triggered"))
        if hasattr(self, 'btn_aktif'):
            self.btn_aktif.clicked.connect(lambda: self.filter_logs("active"))
        if hasattr(self, 'btn_dimatikan'):
            self.btn_dimatikan.clicked.connect(lambda: self.filter_logs("disabled"))
        if hasattr(self, 'btn_hapus'):
            self.btn_hapus.clicked.connect(self.clear_logs)
        if hasattr(self, 'btn_tutup'):
            self.btn_tutup.clicked.connect(self.accept)

    def load_logs(self):
        """Load alarm logs from file"""
        logs = []

        if self.log_file.exists():
            try:
                with open(self.log_file, 'r', encoding='utf-8') as f:
                    logs = json.load(f)
            except Exception as e:
                print(f"Error loading logs: {e}")

        # Filter logs based on current filter
        filtered_logs = self.apply_filter(logs)

        # Display logs in table
        self.display_logs(filtered_logs)

    def apply_filter(self, logs):
        """Apply current filter to logs"""
        if self.current_filter == "all":
            return logs
        elif self.current_filter == "triggered":
            return [log for log in logs if log.get('status') == 'Berbunyi']
        elif self.current_filter == "active":
            return [log for log in logs if log.get('status') == 'Aktif']
        elif self.current_filter == "disabled":
            return [log for log in logs if log.get('status') == 'Dimatikan']
        return logs

    def display_logs(self, logs):
        """Display logs in table"""
        self.tableWidget.setRowCount(0)

        for log in reversed(logs):  # Show newest first
            row = self.tableWidget.rowCount()
            self.tableWidget.insertRow(row)

            # Parse datetime
            timestamp = log.get('timestamp', '')
            try:
                dt = datetime.fromisoformat(timestamp)
                date_str = dt.strftime("%d/%m/%Y")
                time_str = dt.strftime("%H:%M:%S")
            except:
                date_str = "N/A"
                time_str = "N/A"

            # Add items
            self.tableWidget.setItem(row, 0, QTableWidgetItem(date_str))
            self.tableWidget.setItem(row, 1, QTableWidgetItem(time_str))
            self.tableWidget.setItem(row, 2, QTableWidgetItem(log.get('name', 'N/A')))

            # Status with color
            status = log.get('status', 'N/A')
            status_item = QTableWidgetItem(status)

            if status == "Berbunyi":
                status_item.setForeground(Qt.red)
            elif status == "Aktif":
                status_item.setForeground(Qt.darkGreen)
            elif status == "Dimatikan":
                status_item.setForeground(Qt.gray)

            self.tableWidget.setItem(row, 3, status_item)

    def filter_logs(self, filter_type):
        """Filter logs by type"""
        # Reset all buttons
        self.btn_berbunyi.setChecked(False)
        self.btn_aktif.setChecked(False)
        self.btn_dimatikan.setChecked(False)

        # Set current filter
        if self.current_filter == filter_type:
            self.current_filter = "all"
        else:
            self.current_filter = filter_type

            # Check appropriate button
            if filter_type == "triggered":
                self.btn_berbunyi.setChecked(True)
            elif filter_type == "active":
                self.btn_aktif.setChecked(True)
            elif filter_type == "disabled":
                self.btn_dimatikan.setChecked(True)

        # Reload logs with filter
        self.load_logs()

    def clear_logs(self):
        """Clear all logs"""
        from PyQt5.QtWidgets import QMessageBox

        reply = QMessageBox.question(
            self,
            "Konfirmasi",
            "Apakah Anda yakin ingin menghapus semua log?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                if self.log_file.exists():
                    self.log_file.unlink()

                # Clear table
                self.tableWidget.setRowCount(0)

                QMessageBox.information(
                    self,
                    "Berhasil",
                    "Semua log berhasil dihapus!"
                )
            except Exception as e:
                QMessageBox.warning(
                    self,
                    "Error",
                    f"Gagal menghapus log: {str(e)}"
                )

    @staticmethod
    def add_log(alarm_name, status):
        """Static method to add log entry"""
        log_file = Path("data/alarm_logs.json")
        log_file.parent.mkdir(exist_ok=True)

        logs = []
        if log_file.exists():
            try:
                with open(log_file, 'r', encoding='utf-8') as f:
                    logs = json.load(f)
            except:
                pass

        # Add new log
        logs.append({
            'timestamp': datetime.now().isoformat(),
            'name': alarm_name,
            'status': status
        })

        # Keep only last 100 logs
        logs = logs[-100:]

        # Save logs
        try:
            with open(log_file, 'w', encoding='utf-8') as f:
                json.dump(logs, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving log: {e}")