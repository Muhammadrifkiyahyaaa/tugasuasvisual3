import pygame
import os
from pathlib import Path
from typing import Optional


class AlarmPlayer:
    def __init__(self):
        self.is_playing = False
        self.pygame_available = False
        try:
            # Gunakan pengaturan frekuensi standar (44100Hz, 16-bit, stereo)
            # Dan tambahkan buffer yang lebih besar (2048) untuk menangani stream yang buruk
            pygame.mixer.pre_init(44100, -16, 2, 2048)
            pygame.mixer.init()
            self.pygame_available = True
            print("Audio Mixer berhasil diinisialisasi dengan buffer 2048.")
        except Exception as e:
            print(f"Gagal init audio: {e}")

    def play(self, ringtone_path: str):
        if not self.pygame_available:
            return False

        try:
            # Menggunakan path absolut agar Windows tidak bingung
            base_dir = Path("resources/ringtones").absolute()
            filename = os.path.basename(ringtone_path)
            full_path = base_dir / filename

            print(f"DEBUG: Mencoba memutar absolut -> {full_path}")

            if not full_path.exists():
                print(f"ERROR: File TIDAK ADA di: {full_path}")
                return False

            self.stop()
            pygame.mixer.music.load(str(full_path))
            pygame.mixer.music.play(-1)

            self.is_playing = True
            return True
        except Exception as e:
            print(f"Error fatal: {e}")
            return False

    def stop(self):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.unload()  # Membersihkan memory
        except:
            pass
        self.is_playing = False