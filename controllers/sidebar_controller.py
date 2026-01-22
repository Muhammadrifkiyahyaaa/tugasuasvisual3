from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import Qt
from pathlib import Path


class SidebarController(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.init_ui()

    def init_ui(self):
        """Initialize sidebar UI"""
        # Always create manually to avoid UI loading issues
        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        # Title
        title = QLabel("Alarm Lorem Ipsum")
        title.setStyleSheet("""
            QLabel {
                background-color: #1a252f;
                color: white;
                padding: 20px;
                font-size: 16px;
                font-weight: bold;
            }
        """)
        title.setWordWrap(True)
        layout.addWidget(title)

        # Menu buttons
        buttons = [
            ("Alarm", self.show_alarms),
            ("Repeat", self.show_repeat),
            ("Ringtone", self.show_ringtone),
            ("Log", self.show_log),
            ("Setting", self.show_settings)
        ]

        for text, callback in buttons:
            btn = QPushButton(text)
            btn.setStyleSheet(self.get_menu_button_style())
            btn.clicked.connect(callback)
            layout.addWidget(btn)

        layout.addStretch()

        # Set sidebar background
        self.setStyleSheet("""
            QWidget {
                background-color: #2c3e50;
            }
        """)
        self.setFixedWidth(200)

    def get_menu_button_style(self):
        return """
            QPushButton {
                background-color: #34495e;
                color: white;
                border: none;
                padding: 15px;
                text-align: left;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #4a6278;
            }
            QPushButton:pressed {
                background-color: #2c3e50;
            }
        """

    def show_alarms(self):
        """Show alarms view"""
        print("Showing alarms...")
        # Main window already shows alarms by default

    def show_repeat(self):
        """Show repeat configuration"""
        try:
            from controllers.repeat_config_controller import RepeatConfigController
            dialog = RepeatConfigController(self)
            dialog.exec_()
        except Exception as e:
            print(f"Error opening repeat config: {e}")

    def show_ringtone(self):
        """Show ringtone manager"""
        try:
            from controllers.ringtone_controller import RingtoneController
            dialog = RingtoneController(self)
            dialog.exec_()
        except Exception as e:
            print(f"Error opening ringtone manager: {e}")

    def show_log(self):
        """Show alarm log"""
        try:
            from controllers.log_controller import LogController
            dialog = LogController(self)
            dialog.exec_()
        except Exception as e:
            print(f"Error opening log: {e}")

    def show_settings(self):
        """Show settings"""
        try:
            from controllers.settings_controller import SettingsController
            dialog = SettingsController(self)
            dialog.exec_()
        except Exception as e:
            print(f"Error opening settings: {e}")