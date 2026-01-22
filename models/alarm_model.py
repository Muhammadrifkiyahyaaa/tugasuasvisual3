import mysql.connector
from datetime import datetime , timedelta
from typing import List, Optional


class Alarm:
    def __init__(self, time: str, name: str, ringtone: str,
                 repeat: str, days: List[str] = None, enabled: bool = True,
                 alarm_id: int = None, user_id: int = 1):
        self.id = alarm_id
        self.user_id = user_id
        self.time = time  # Format: "HH:mm:ss" atau "HH:mm"
        self.name = name
        self.ringtone = ringtone
        self.repeat = repeat
        self.days = days or []
        self.enabled = enabled

class AlarmDatabase:
    def __init__(self):
        self.db_config = {
            'host': 'localhost',
            'user': 'root',
            'password': '',
            'database': 'db_alarm',
            'autocommit': True
        }

    def get_connection(self):
        return mysql.connector.connect(**self.db_config)

    def get_all(self) -> List[Alarm]:
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        alarms = []
        try:
            # Mengambil data untuk user_id 1 (Rifki)
            cursor.execute("SELECT * FROM alarm WHERE user_id = 1 ORDER BY time ASC")
            for row in cursor.fetchall():
                # MySQL TIME sering balik sebagai timedelta, kita ubah ke string HH:mm:ss
                t = row['time']
                if isinstance(t, timedelta):
                    total_seconds = int(t.total_seconds())
                    hours = total_seconds // 3600
                    minutes = (total_seconds % 3600) // 60
                    seconds = total_seconds % 60
                    time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
                else:
                    time_str = str(t)

                alarms.append(Alarm(
                    alarm_id=row['id'],
                    user_id=row['user_id'],
                    time=time_str,
                    name=row['label'],
                    ringtone=row['sound_path'],
                    repeat=row['repeat'],
                    enabled=bool(row['active'])
                ))
        finally:
            cursor.close()
            conn.close()
        return alarms

    def add_alarm(self, alarm: Alarm):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            sql = "INSERT INTO alarm (user_id, time, label, `repeat`, active, sound_path) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (1, alarm.time, alarm.name, alarm.repeat, 1, alarm.ringtone))
        finally:
            cursor.close()
            conn.close()

    def get_by_id(self, alarm_id) -> Optional[Alarm]:
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM alarm WHERE id = %s", (alarm_id,))
            row = cursor.fetchone()
            if row:
                return Alarm(alarm_id=row['id'], time=str(row['time']), name=row['label'],
                             ringtone=row['sound_path'], repeat=row['repeat'], enabled=bool(row['active']))
        finally:
            cursor.close()
            conn.close()
        return None

    def update_alarm(self, alarm_id, alarm: Alarm):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            sql = "UPDATE alarm SET time=%s, label=%s, sound_path=%s, `repeat`=%s, active=%s WHERE id=%s"
            cursor.execute(sql, (alarm.time, alarm.name, alarm.ringtone, alarm.repeat, 1 if alarm.enabled else 0, alarm_id))
        finally:
            cursor.close()
            conn.close()

    def delete_alarm(self, alarm_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM alarm WHERE id = %s", (alarm_id,))
        finally:
            cursor.close()
            conn.close()