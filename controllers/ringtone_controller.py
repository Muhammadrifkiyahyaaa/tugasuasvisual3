from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QComboBox,
                             QFileDialog, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.uic import loadUi
from pathlib import Path
import shutil
from utils.alarm_player import AlarmPlayer


class RingtoneController(QDialog):
    """Controller for ringtone management"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.player = AlarmPlayer()
        self.ringtones_dir = Path("resources/ringtones")
        self.ringtones_dir.mkdir(parents=True, exist_ok=True)
        self.init_ui()
        self.load_ringtones()

    def init_ui(self):
        """Initialize UI"""
        ui_file = Path("ui_files/manage_ringtone.ui")

        if ui_file.exists():
            loadUi(str(ui_file), self)
            self.setup_connections()
        else:
            # Create UI manually
            self.setWindowTitle("Kelola Ringtone")
            self.setFixedSize(450, 350)
            self.setModal(True)

            # Main layout
            layout = QVBoxLayout(self)
            layout.setSpacing(15)
            layout.setContentsMargins(30, 30, 30, 30)

            # Title
            title = QLabel("KELOLA RINGTONE")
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

            # Ringtone label
            ringtone_label = QLabel("RINGTONE")
            ringtone_label.setStyleSheet("""
                QLabel {
                    font-size: 14px;
                    font-weight: bold;
                    color: #34495e;
                    padding: 5px;
                }
            """)
            layout.addWidget(ringtone_label)

            # Ringtone dropdown
            self.comboBox_ringtone = QComboBox()
            self.comboBox_ringtone.setStyleSheet("""
                QComboBox {
                    padding: 10px;
                    font-size: 14px;
                    border: 2px solid #bdc3c7;
                    border-radius: 5px;
                    background-color: white;
                }
                QComboBox:hover {
                    border: 2px solid #3498db;
                }
            """)
            layout.addWidget(self.comboBox_ringtone)

            layout.addSpacing(20)

            # Buttons
            button_style = """
                QPushButton {
                    background-color: #34495e;
                    color: white;
                    border: none;
                    padding: 12px;
                    border-radius: 5px;
                    font-size: 14px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #4a6278;
                }
                QPushButton:pressed {
                    background-color: #2c3e50;
                }
            """

            self.btn_tambah = QPushButton("Tambah")
            self.btn_tambah.setStyleSheet(button_style)
            self.btn_tambah.clicked.connect(self.add_ringtone)
            layout.addWidget(self.btn_tambah)

            self.btn_hapus = QPushButton("Hapus")
            self.btn_hapus.setStyleSheet(button_style)
            self.btn_hapus.clicked.connect(self.delete_ringtone)
            layout.addWidget(self.btn_hapus)

            self.btn_preview = QPushButton("Preview Suara")
            self.btn_preview.setStyleSheet("""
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
            self.btn_preview.clicked.connect(self.preview_ringtone)
            layout.addWidget(self.btn_preview)

            layout.addStretch()

            # Set dialog style
            self.setStyleSheet("""
                QDialog {
                    background-color: #ecf0f1;
                }
            """)

    def setup_connections(self):
        """Setup signal connections for UI loaded from file"""
        if hasattr(self, 'btn_tambah'):
            self.btn_tambah.clicked.connect(self.add_ringtone)
        if hasattr(self, 'btn_hapus'):
            self.btn_hapus.clicked.connect(self.delete_ringtone)
        if hasattr(self, 'btn_preview'):
            self.btn_preview.clicked.connect(self.preview_ringtone)

    def load_ringtones(self):
        """Load available ringtones"""
        self.comboBox_ringtone.clear()

        # Get all mp3 files in ringtones directory
        ringtones = []
        for file in self.ringtones_dir.glob("*.mp3"):
            ringtones.append(file.stem)

        # Add default ringtones if none exist
        if not ringtones:
            ringtones = ["KIW", "Bell", "Classic"]

        self.comboBox_ringtone.addItems(sorted(ringtones))

    def add_ringtone(self):
        """Add new ringtone from file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Pilih File Ringtone",
            "",
            "Audio Files (*.mp3 *.wav *.ogg)"
        )

        if file_path:
            source = Path(file_path)
            destination = self.ringtones_dir / source.name

            try:
                # Copy file to ringtones directory
                shutil.copy2(source, destination)

                # Reload ringtones
                self.load_ringtones()

                # Select the new ringtone
                index = self.comboBox_ringtone.findText(source.stem)
                if index >= 0:
                    self.comboBox_ringtone.setCurrentIndex(index)

                QMessageBox.information(
                    self,
                    "Berhasil",
                    f"Ringtone '{source.name}' berhasil ditambahkan!"
                )
            except Exception as e:
                QMessageBox.warning(
                    self,
                    "Error",
                    f"Gagal menambahkan ringtone: {str(e)}"
                )

    def delete_ringtone(self):
        """Delete selected ringtone"""
        current_ringtone = self.comboBox_ringtone.currentText()

        if not current_ringtone:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Tidak ada ringtone yang dipilih!"
            )
            return

        # Confirm deletion
        reply = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus ringtone '{current_ringtone}'?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                # Find and delete the file
                for file in self.ringtones_dir.glob(f"{current_ringtone}.*"):
                    file.unlink()

                # Reload ringtones
                self.load_ringtones()

                QMessageBox.information(
                    self,
                    "Berhasil",
                    f"Ringtone '{current_ringtone}' berhasil dihapus!"
                )
            except Exception as e:
                QMessageBox.warning(
                    self,
                    "Error",
                    f"Gagal menghapus ringtone: {str(e)}"
                )

    def preview_ringtone(self):
        """Preview selected ringtone"""
        current_ringtone = self.comboBox_ringtone.currentText()

        if not current_ringtone:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Tidak ada ringtone yang dipilih!"
            )
            return

        # Stop any currently playing sound
        self.player.stop()

        # Find the file
        ringtone_file = None
        for file in self.ringtones_dir.glob(f"{current_ringtone}.*"):
            ringtone_file = file
            break

        if ringtone_file and ringtone_file.exists():
            # Preview for 5 seconds
            success = self.player.preview(str(ringtone_file), duration=5)
            if not success:
                QMessageBox.warning(
                    self,
                    "Error",
                    "Gagal memutar ringtone!"
                )
        else:
            QMessageBox.warning(
                self,
                "Error",
                f"File ringtone '{current_ringtone}' tidak ditemukan!"
            )

    def closeEvent(self, event):
        """Stop player when dialog closes"""
        self.player.stop()
        super().closeEvent(event)