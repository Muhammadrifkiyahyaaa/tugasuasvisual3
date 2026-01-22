import os  # <--- 1. JANGAN LUPA IMPORT OS DISINI
from PyQt5.QtWidgets import QMainWindow, QTimeEdit, QLineEdit, QComboBox, QPushButton
from PyQt5.QtCore import QTime
from PyQt5.uic import loadUi
from pathlib import Path


class AddAlarmController(QMainWindow):
    def __init__(self, alarm_controller, parent=None):
        super().__init__(parent)
        self.alarm_controller = alarm_controller
        self.selected_days = []

        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        """Initialize UI"""
        ui_file = Path("ui_files/add_alarm.ui")

        if ui_file.exists():
            loadUi(str(ui_file), self)
        else:
            # Fallback jika file .ui tidak ditemukan
            self.setWindowTitle("Tambah Alarm")
            self.setFixedSize(400, 300)

            self.timeEdit = QTimeEdit(self)
            self.timeEdit.setGeometry(30, 50, 340, 40)
            self.timeEdit.setDisplayFormat("HH:mm")

            self.lineEdit_nama = QLineEdit(self)
            self.lineEdit_nama.setGeometry(140, 120, 230, 30)

            self.comboBox_ringtone = QComboBox(self)
            self.comboBox_ringtone.setGeometry(140, 160, 230, 30)
            # Item default ini akan tertimpa oleh load_ringtones nanti
            self.comboBox_ringtone.addItems(["KIW", "Bell", "Classic"])

            self.comboBox_repeat = QComboBox(self)
            self.comboBox_repeat.setGeometry(140, 200, 230, 30)
            self.comboBox_repeat.addItems(["Once", "Daily", "Custom"])

            self.btn_simpan = QPushButton("SIMPAN", self)
            self.btn_simpan.setGeometry(30, 250, 340, 40)

        # Set default time ke waktu sekarang
        if hasattr(self, 'timeEdit'):
            self.timeEdit.setTime(QTime.currentTime())

        # 2. PANGGIL FUNGSI LOAD RINGTONES DISINI (Di akhir init_ui)
        # <--- TAMBAHAN BARU: Memanggil fungsi scan folder
        self.load_ringtones()

        # 3. MASUKKAN FUNGSI BARU INI SEJAJAR DENGAN FUNCTION LAIN

    def load_ringtones(self):
        """Membaca file dari folder resources/ringtones"""
        # Sesuaikan path berdasarkan struktur di PyCharm Anda
        # Folder 'ringtones' ada di dalam 'resources'
        folder_path = Path("resources/ringtones")

        print(f"Mencoba mencari ringtone di: {folder_path.absolute()}")  # Untuk debug di console

        if folder_path.exists() and folder_path.is_dir():
            # Ambil file .mp3 atau .wav
            files = [f.name for f in folder_path.glob("*") if f.suffix in ['.mp3', '.wav']]

            if files:
                if hasattr(self, 'comboBox_ringtone'):
                    self.comboBox_ringtone.clear()
                    self.comboBox_ringtone.addItems(files)
                    print(f"Berhasil memuat: {files}")
            else:
                print("Folder ringtones ditemukan, tapi isinya kosong.")
        else:
            print(f"FOLDER TIDAK DITEMUKAN: {folder_path.absolute()}")

    def connect_signals(self):
        """Connect signals"""
        if hasattr(self, 'btn_simpan'):
            self.btn_simpan.clicked.connect(self.save_alarm)

        if hasattr(self, 'comboBox_repeat'):
            self.comboBox_repeat.currentTextChanged.connect(self.handle_repeat_change)

    def handle_repeat_change(self, text):
        """Handle repeat option change"""
        if text == "Custom":
            from .repeat_config_controller import RepeatConfigController
            dialog = RepeatConfigController(self)
            if hasattr(dialog, 'exec_') and dialog.exec_():
                self.selected_days = dialog.get_selected_days()

    def save_alarm(self):
        try:
            # 1. Ambil data dari UI
            time = self.timeEdit.time().toString("HH:mm:ss")

            nama_obj = getattr(self, 'lineEdit_nama', None)
            name = nama_obj.text() if nama_obj else "Alarm"

            ringtone = self.comboBox_ringtone.currentText()
            repeat = self.comboBox_repeat.currentText()
            days = self.selected_days if repeat == "Custom" else []

            # 2. Kirim ke controller utama untuk simpan ke DB
            self.alarm_controller.add_alarm(time, name, ringtone, repeat, days)

            print(f"Berhasil menyimpan: {name} pada {time}")
            self.close()

        except Exception as e:
            print(f"Gagal menyimpan karena: {e}")