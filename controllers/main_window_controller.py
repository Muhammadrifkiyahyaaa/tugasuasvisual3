from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QTableWidget, QTableWidgetItem,
                             QHeaderView, QMessageBox, QAbstractItemView)
from PyQt5.QtCore import Qt
from controllers.alarm_controller import AlarmController
from controllers.add_alarm_controller import AddAlarmController
from controllers.edit_alarm_controller import EditAlarmController
from controllers.sidebar_controller import SidebarController


# Class AlarmItemWidget dihapus karena kita ganti pakai Table

class MainWindowController(QMainWindow):
    def __init__(self):
        super().__init__()
        self.alarm_controller = AlarmController()
        self.sidebar = None

        # Variabel untuk tabel
        self.table_alarm = None

        self.init_ui()
        self.connect_signals()
        self.load_alarms()

    def init_ui(self):
        """Initialize main window UI dengan Tabel"""
        self.setWindowTitle("Alarm App")
        self.setGeometry(100, 100, 800, 500)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        # 1. Sidebar
        self.sidebar = SidebarController(self)
        main_layout.addWidget(self.sidebar, stretch=1)

        # 2. Content area
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)

        # Title
        title = QLabel("DAFTAR ALARM")
        title.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;
                padding: 15px;
                color: #2c3e50;
            }
        """)
        title.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(title)

        # --- BAGIAN TABEL (PENGGANTI SCROLL AREA) ---
        self.table_alarm = QTableWidget()

        # Atur jumlah kolom (Misal: Waktu, Nama, Status)
        self.table_alarm.setColumnCount(3)
        self.table_alarm.setHorizontalHeaderLabels(["Waktu", "Nama Alarm", "Status"])

        # Agar kolom memenuhi lebar layar (seperti contoh gambar 2)
        header = self.table_alarm.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # Kolom waktu pas konten
        header.setSectionResizeMode(1, QHeaderView.Stretch)  # Kolom nama memenuhi sisa
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)  # Kolom status pas konten

        # Styling Tabel agar mirip contoh (Grid lines, header color)
        self.table_alarm.setStyleSheet("""
            QTableWidget {
                background-color: white;
                gridline-color: #dcdde1;
                font-size: 14px;
            }
            QHeaderView::section {
                background-color: #ecf0f1;
                padding: 5px;
                border: 1px solid #dcdde1;
                font-weight: bold;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
        """)

        # Pengaturan perilaku tabel
        self.table_alarm.setSelectionBehavior(QAbstractItemView.SelectRows)  # Pilih satu baris full
        self.table_alarm.setSelectionMode(QAbstractItemView.SingleSelection)  # Hanya bisa pilih 1 baris
        self.table_alarm.setEditTriggers(QAbstractItemView.NoEditTriggers)  # Tidak bisa diedit langsung di tabel
        self.table_alarm.verticalHeader().setVisible(False)  # Hilangkan nomor baris di kiri

        content_layout.addWidget(self.table_alarm)
        # --------------------------------------------

        # Bottom buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        self.btn_edit = QPushButton("Edit")
        self.btn_delete = QPushButton("Hapus")
        self.btn_add = QPushButton("Tambah")

        button_style = self.get_button_style()
        self.btn_edit.setStyleSheet(button_style)
        self.btn_delete.setStyleSheet(button_style)
        self.btn_add.setStyleSheet(button_style + """
            QPushButton {
                background-color: #27ae60;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)

        button_layout.addWidget(self.btn_edit)
        button_layout.addWidget(self.btn_delete)
        button_layout.addWidget(self.btn_add)

        content_layout.addLayout(button_layout)

        main_layout.addWidget(content_widget, stretch=4)

        # Set window style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #ecf0f1;
            }
        """)

    def get_button_style(self):
        return """
            QPushButton {
                background-color: #34495e;
                color: white;
                border: none;
                padding: 12px 20px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #4a6278;
            }
            QPushButton:pressed {
                background-color: #2c3e50;
            }
        """

    def connect_signals(self):
        """Connect signals and slots"""
        if hasattr(self, 'btn_add'):
            self.btn_add.clicked.connect(self.open_add_alarm)
        if hasattr(self, 'btn_edit'):
            self.btn_edit.clicked.connect(self.edit_selected_row)  # Updated logic
        if hasattr(self, 'btn_delete'):
            self.btn_delete.clicked.connect(self.delete_selected_row)  # Updated logic

        self.alarm_controller.alarms_updated.connect(self.load_alarms)
        self.alarm_controller.alarm_triggered.connect(self.show_alarm_notification)

        # Double click pada baris tabel untuk edit
        self.table_alarm.doubleClicked.connect(self.edit_selected_row)

    def load_alarms(self):
        """Load and display all alarms into Table"""
        alarms = self.alarm_controller.get_all_alarms()

        # Reset tabel
        self.table_alarm.setRowCount(0)

        if alarms:
            # Loop data alarm dan masukkan ke baris tabel
            for row_idx, alarm in enumerate(alarms):
                self.table_alarm.insertRow(row_idx)

                # Kolom 0: Waktu
                self.table_alarm.setItem(row_idx, 0, QTableWidgetItem(str(alarm.time)))

                # Kolom 1: Nama
                self.table_alarm.setItem(row_idx, 1, QTableWidgetItem(str(alarm.name)))

                # Kolom 2: Status (ON/OFF)
                status_text = "Aktif" if alarm.enabled else "Mati"
                self.table_alarm.setItem(row_idx, 2, QTableWidgetItem(status_text))

                # Simpan ID alarm di data tersembunyi baris ini untuk keperluan Edit/Hapus
                self.table_alarm.item(row_idx, 0).setData(Qt.UserRole, alarm.id)

    # --- LOGIKA BARU UNTUK MENGAMBIL DATA DARI TABEL ---

    def get_selected_alarm_id(self):
        """Mendapatkan ID alarm dari baris yang dipilih"""
        current_row = self.table_alarm.currentRow()
        if current_row >= 0:
            # Mengambil ID yang tadi disimpan di UserRole
            return self.table_alarm.item(current_row, 0).data(Qt.UserRole)
        return None

    def get_selected_alarm_object(self):
        """Mencari objek alarm berdasarkan ID baris yang dipilih"""
        alarm_id = self.get_selected_alarm_id()
        if alarm_id:
            alarms = self.alarm_controller.get_all_alarms()
            for alarm in alarms:
                if alarm.id == alarm_id:
                    return alarm
        return None

    def edit_selected_row(self):
        """Fungsi Edit ketika tombol Edit ditekan"""
        selected_alarm = self.get_selected_alarm_object()
        if selected_alarm:
            self.open_edit_alarm(selected_alarm)
        else:
            QMessageBox.warning(self, "Peringatan", "Pilih alarm yang ingin diedit terlebih dahulu!")

    def delete_selected_row(self):
        """Fungsi Hapus ketika tombol Hapus ditekan"""
        selected_alarm = self.get_selected_alarm_object()
        if selected_alarm:
            reply = QMessageBox.question(
                self, "Konfirmasi Hapus",
                f"Apakah Anda yakin ingin menghapus alarm '{selected_alarm.name}'?",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                self.alarm_controller.delete_alarm(selected_alarm.id)
        else:
            QMessageBox.warning(self, "Peringatan", "Pilih alarm yang ingin dihapus terlebih dahulu!")

    # ----------------------------------------------------

    def open_add_alarm(self):
        self.add_window = AddAlarmController(self.alarm_controller, self)
        self.add_window.show()

    def open_edit_alarm(self, alarm):
        dialog = EditAlarmController(self.alarm_controller, alarm, self)
        dialog.exec_()

    def show_alarm_notification(self, alarm):
        msg = QMessageBox(self)
        msg.setWindowTitle("⏰ ALARM!")
        msg.setText(f"<h2>{alarm.name}</h2><p>Waktu: {alarm.time}</p>")
        msg.setStandardButtons(QMessageBox.Ok)
        msg.buttonClicked.connect(lambda: self.alarm_controller.stop_alarm())
        msg.exec_()