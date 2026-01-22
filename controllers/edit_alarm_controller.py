from PyQt5.QtWidgets import QDialog, QTimeEdit, QLineEdit, QComboBox, QPushButton, QCheckBox
from PyQt5.QtCore import QTime
from PyQt5.uic import loadUi
from pathlib import Path


class EditAlarmController(QDialog):
    def __init__(self, alarm_controller, alarm, parent=None):
        super().__init__(parent)
        self.alarm_controller = alarm_controller
        self.alarm = alarm
        self.selected_days = alarm.days.copy()
        self.init_ui()
        self.load_alarm_data()
        self.connect_signals()

    def init_ui(self):
        """Initialize UI"""
        ui_file = Path("ui_files/edit_alarm.ui")
        if ui_file.exists():
            loadUi(str(ui_file), self)
        else:
            # Create basic UI
            self.setWindowTitle("Edit Alarm")
            self.setFixedSize(400, 350)

            self.timeEdit = QTimeEdit(self)
            self.timeEdit.setGeometry(30, 50, 340, 40)
            self.timeEdit.setDisplayFormat("HH:mm")

            self.lineEdit_nama = QLineEdit(self)
            self.lineEdit_nama.setGeometry(140, 120, 230, 30)

            self.comboBox_ringtone = QComboBox(self)
            self.comboBox_ringtone.setGeometry(140, 160, 230, 30)
            self.comboBox_ringtone.addItems(["KIW", "Bell", "Classic"])

            self.checkBox_repeat = QCheckBox("Repeat", self)
            self.checkBox_repeat.setGeometry(40, 200, 100, 30)

            self.btn_update = QPushButton("Update", self)
            self.btn_update.setGeometry(30, 250, 160, 40)

            self.btn_hapus = QPushButton("Hapus", self)
            self.btn_hapus.setGeometry(210, 250, 160, 40)

    def load_alarm_data(self):
        """Load alarm data into form"""
        # Set time
        time_parts = self.alarm.time.split(":")
        self.timeEdit.setTime(QTime(int(time_parts[0]), int(time_parts[1])))

        # Set name
        if hasattr(self, 'lineEdit_nama'):
            self.lineEdit_nama.setText(self.alarm.name)

        # Set ringtone
        if hasattr(self, 'comboBox_ringtone'):
            index = self.comboBox_ringtone.findText(self.alarm.ringtone)
            if index >= 0:
                self.comboBox_ringtone.setCurrentIndex(index)

        # Set repeat
        if hasattr(self, 'checkBox_repeat'):
            self.checkBox_repeat.setChecked(self.alarm.repeat != "Once")

    def connect_signals(self):
        """Connect signals"""
        if hasattr(self, 'btn_update'):
            self.btn_update.clicked.connect(self.update_alarm)

        if hasattr(self, 'btn_hapus'):
            self.btn_hapus.clicked.connect(self.delete_alarm)

    def update_alarm(self):
        """Update the alarm"""
        time = self.timeEdit.time().toString("HH:mm")
        name = self.lineEdit_nama.text() or "Alarm"
        ringtone = self.comboBox_ringtone.currentText()

        if hasattr(self, 'checkBox_repeat'):
            repeat = "Daily" if self.checkBox_repeat.isChecked() else "Once"
        else:
            repeat = self.alarm.repeat

        self.alarm_controller.update_alarm(
            self.alarm.id, time, name, ringtone, repeat, self.selected_days
        )
        self.accept()

    def delete_alarm(self):
        """Delete the alarm"""
        self.alarm_controller.delete_alarm(self.alarm.id)
        self.accept()