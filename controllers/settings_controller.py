from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QLineEdit,
                             QComboBox, QFormLayout, QMessageBox,
                             QWidget, QInputDialog)
from PyQt5.QtCore import Qt
from PyQt5.uic import loadUi
from pathlib import Path
import json


class SettingsController(QDialog):
    """Controller for user settings"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings_file = Path("data/user_settings.json")
        self.settings = self.load_settings()
        self.init_ui()
        self.load_user_data()

    def init_ui(self):
        """Initialize UI"""
        ui_file = Path("ui_files/settings.ui")

        if ui_file.exists():
            loadUi(str(ui_file), self)
            self.setup_connections()
        else:
            # Create UI manually
            self.setWindowTitle("Pengaturan User")
            self.setFixedSize(500, 400)
            self.setModal(True)

            # Main layout
            layout = QVBoxLayout(self)
            layout.setSpacing(20)
            layout.setContentsMargins(30, 30, 30, 30)

            # Title
            title = QLabel("PENGATURAN USER")
            title.setStyleSheet("""
                QLabel {
                    font-size: 22px;
                    font-weight: bold;
                    color: #2c3e50;
                    padding: 15px;
                }
            """)
            title.setAlignment(Qt.AlignCenter)
            layout.addWidget(title)

            # Form layout
            form_layout = QFormLayout()
            form_layout.setSpacing(15)
            form_layout.setLabelAlignment(Qt.AlignRight | Qt.AlignVCenter)

            # Username
            username_label = QLabel("USERNAME")
            username_label.setStyleSheet("""
                QLabel {
                    font-size: 13px;
                    font-weight: bold;
                    color: #34495e;
                }
            """)
            self.lineEdit_username = QLineEdit()
            self.lineEdit_username.setStyleSheet("""
                QLineEdit {
                    padding: 10px;
                    font-size: 13px;
                    border: 2px solid #bdc3c7;
                    border-radius: 5px;
                    background-color: white;
                }
                QLineEdit:focus {
                    border: 2px solid #3498db;
                }
            """)
            form_layout.addRow(username_label, self.lineEdit_username)

            # Email
            email_label = QLabel("EMAIL")
            email_label.setStyleSheet("""
                QLabel {
                    font-size: 13px;
                    font-weight: bold;
                    color: #34495e;
                }
            """)
            self.lineEdit_email = QLineEdit()
            self.lineEdit_email.setStyleSheet("""
                QLineEdit {
                    padding: 10px;
                    font-size: 13px;
                    border: 2px solid #bdc3c7;
                    border-radius: 5px;
                    background-color: white;
                }
                QLineEdit:focus {
                    border: 2px solid #3498db;
                }
            """)
            form_layout.addRow(email_label, self.lineEdit_email)

            # Notification
            notif_label = QLabel("NOTIFIKASI")
            notif_label.setStyleSheet("""
                QLabel {
                    font-size: 13px;
                    font-weight: bold;
                    color: #34495e;
                }
            """)
            self.comboBox_notifikasi = QComboBox()
            self.comboBox_notifikasi.addItems(["Ya", "Tidak"])
            self.comboBox_notifikasi.setStyleSheet("""
                QComboBox {
                    padding: 10px;
                    font-size: 13px;
                    border: 2px solid #bdc3c7;
                    border-radius: 5px;
                    background-color: white;
                }
                QComboBox:hover {
                    border: 2px solid #3498db;
                }
            """)
            form_layout.addRow(notif_label, self.comboBox_notifikasi)

            layout.addLayout(form_layout)

            layout.addSpacing(20)

            # Buttons
            button_layout = QHBoxLayout()
            button_layout.setSpacing(15)

            self.btn_ganti_password = QPushButton("GANTI PASSWORD")
            self.btn_ganti_password.setStyleSheet("""
                QPushButton {
                    background-color: #e67e22;
                    color: white;
                    border: none;
                    padding: 12px 20px;
                    border-radius: 5px;
                    font-size: 13px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #d35400;
                }
                QPushButton:pressed {
                    background-color: #ba4a00;
                }
            """)
            self.btn_ganti_password.clicked.connect(self.change_password)

            self.btn_simpan = QPushButton("SIMPAN")
            self.btn_simpan.setStyleSheet("""
                QPushButton {
                    background-color: #27ae60;
                    color: white;
                    border: none;
                    padding: 12px 30px;
                    border-radius: 5px;
                    font-size: 13px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #229954;
                }
                QPushButton:pressed {
                    background-color: #1e8449;
                }
            """)
            self.btn_simpan.clicked.connect(self.save_settings)

            button_layout.addWidget(self.btn_ganti_password)
            button_layout.addStretch()
            button_layout.addWidget(self.btn_simpan)

            layout.addLayout(button_layout)

            # Set dialog style
            self.setStyleSheet("""
                QDialog {
                    background-color: #ecf0f1;
                }
            """)

    def setup_connections(self):
        """Setup signal connections for UI loaded from file"""
        if hasattr(self, 'btn_ganti_password'):
            self.btn_ganti_password.clicked.connect(self.change_password)
        if hasattr(self, 'btn_simpan'):
            self.btn_simpan.clicked.connect(self.save_settings)

    def load_settings(self):
        """Load settings from file"""
        default_settings = {
            'username': '',
            'email': '',
            'notification': True
        }

        if self.settings_file.exists():
            try:
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading settings: {e}")

        return default_settings

    def load_user_data(self):
        """Load user data into form"""
        if hasattr(self, 'lineEdit_username'):
            self.lineEdit_username.setText(self.settings.get('username', ''))

        if hasattr(self, 'lineEdit_email'):
            self.lineEdit_email.setText(self.settings.get('email', ''))

        if hasattr(self, 'comboBox_notifikasi'):
            notif = self.settings.get('notification', True)
            self.comboBox_notifikasi.setCurrentText("Ya" if notif else "Tidak")

    def save_settings(self):
        """Save settings to file"""
        # Get values from form
        username = self.lineEdit_username.text().strip()
        email = self.lineEdit_email.text().strip()
        notification = self.comboBox_notifikasi.currentText() == "Ya"

        # Validate
        if not username:
            QMessageBox.warning(
                self,
                "Validasi",
                "Username tidak boleh kosong!"
            )
            return

        if email and '@' not in email:
            QMessageBox.warning(
                self,
                "Validasi",
                "Format email tidak valid!"
            )
            return

        # Update settings
        self.settings['username'] = username
        self.settings['email'] = email
        self.settings['notification'] = notification

        # Save to file
        try:
            self.settings_file.parent.mkdir(exist_ok=True)
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)

            QMessageBox.information(
                self,
                "Berhasil",
                "Pengaturan berhasil disimpan!"
            )
            self.accept()
        except Exception as e:
            QMessageBox.warning(
                self,
                "Error",
                f"Gagal menyimpan pengaturan: {str(e)}"
            )

    def change_password(self):
        """Change user password"""
        # Get current password
        current_password = self.settings.get('password', '')

        # If password exists, verify it first
        if current_password:
            password, ok = QInputDialog.getText(
                self,
                "Password Lama",
                "Masukkan password lama:",
                QLineEdit.Password
            )

            if not ok:
                return

            if password != current_password:
                QMessageBox.warning(
                    self,
                    "Error",
                    "Password lama salah!"
                )
                return

        # Get new password
        new_password, ok = QInputDialog.getText(
            self,
            "Password Baru",
            "Masukkan password baru:",
            QLineEdit.Password
        )

        if not ok or not new_password:
            return

        # Confirm new password
        confirm_password, ok = QInputDialog.getText(
            self,
            "Konfirmasi Password",
            "Konfirmasi password baru:",
            QLineEdit.Password
        )

        if not ok:
            return

        if new_password != confirm_password:
            QMessageBox.warning(
                self,
                "Error",
                "Password tidak cocok!"
            )
            return

        # Save new password
        self.settings['password'] = new_password

        try:
            self.settings_file.parent.mkdir(exist_ok=True)
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)

            QMessageBox.information(
                self,
                "Berhasil",
                "Password berhasil diubah!"
            )
        except Exception as e:
            QMessageBox.warning(
                self,
                "Error",
                f"Gagal mengubah password: {str(e)}"
            )

    @staticmethod
    def get_notification_setting():
        """Get notification setting"""
        settings_file = Path("data/user_settings.json")
        if settings_file.exists():
            try:
                with open(settings_file, 'r', encoding='utf-8') as f:
                    settings = json.load(f)
                    return settings.get('notification', True)
            except:
                pass
        return True