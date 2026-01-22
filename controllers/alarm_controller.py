from PyQt5.QtCore import QTimer, QTime, QObject, pyqtSignal
from datetime import datetime
from models.alarm_model import AlarmDatabase, Alarm
from utils.alarm_player import AlarmPlayer
from controllers.log_controller import LogController # Letakkan di paling atas

class AlarmController(QObject):
    alarm_triggered = pyqtSignal(Alarm)
    alarms_updated = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.db = AlarmDatabase()
        self.player = AlarmPlayer()
        self.timer = QTimer()
        self.timer.timeout.connect(self.check_alarms)
        self.timer.start(1000) # Cek setiap detik
        self.active_alarm = None

    def check_alarms(self):
        if self.player.is_playing:
            return

        current_time = QTime.currentTime().toString("HH:mm")
        current_day = self.get_current_day()

        for alarm in self.db.get_all():
            if not alarm.enabled:
                continue

            # Karena di DB "HH:mm:ss", kita ambil 5 karakter depan saja "HH:mm"
            db_time_short = alarm.time[:5]

            if db_time_short == current_time:
                if self.should_alarm_trigger(alarm, current_day):
                    self.trigger_alarm(alarm)
                    break

    def should_alarm_trigger(self, alarm: Alarm, current_day: str) -> bool:
        if alarm.repeat == "Once" or alarm.repeat == "Daily":
            return True
        elif alarm.repeat == "Custom":
            # Pastikan format hari di DB dan sistem sama
            return current_day in alarm.days
        return False

    def get_current_day(self) -> str:
        days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
        return days[datetime.now().weekday()]

    def trigger_alarm(self, alarm: Alarm):
        self.active_alarm = alarm

        ringtone_name = alarm.ringtone

        # 1. Cek ekstensi file
        if not (ringtone_name.lower().endswith('.mp3') or ringtone_name.lower().endswith('.wav')):
            ringtone_name = f"{ringtone_name}.mp3"

        ringtone_path = f"resources/ringtones/{ringtone_name}"

        # 2. Picu pemutar musik dan sinyal UI (CUKUP SATU KALI SAJA)
        print(f"Controller memicu alarm dengan file: {ringtone_path}")
        self.player.play(ringtone_path)
        self.alarm_triggered.emit(alarm)

        # 3. Update status jika tipe alarm adalah "Once"
        if alarm.repeat == "Once":
            alarm.enabled = False
            self.db.update_alarm(alarm.id, alarm)
            self.alarms_updated.emit()

        # 4. Tambahkan catatan ke Log (menggunakan file log_controller.py Anda)
        LogController.add_log(alarm.name, "Berbunyi")

    def stop_alarm(self):
        self.player.stop()
        self.active_alarm = None

    def add_alarm(self, time: str, name: str, ringtone: str, repeat: str, days: list = None):
        alarm = Alarm(time, name, ringtone, repeat, days)
        self.db.add_alarm(alarm)
        self.alarms_updated.emit()
        return alarm

    def delete_alarm(self, alarm_id):
        self.db.delete_alarm(alarm_id)
        self.alarms_updated.emit()

    def toggle_alarm(self, alarm_id):
        alarm = self.db.get_by_id(alarm_id)
        if alarm:
            alarm.enabled = not alarm.enabled
            self.db.update_alarm(alarm_id, alarm)
            self.alarms_updated.emit()

    def get_all_alarms(self):
        return self.db.get_all()