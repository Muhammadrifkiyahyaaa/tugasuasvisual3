import os
import subprocess
from pathlib import Path


def convert_ui_files():
    """Konversi semua file .ui ke .py"""
    ui_dir = Path("ui_files")
    output_dir = Path("converted_ui")

    # Buat folder output jika belum ada
    output_dir.mkdir(exist_ok=True)

    # Buat __init__.py
    (output_dir / "__init__.py").touch()

    # Konversi setiap file .ui
    for ui_file in ui_dir.glob("*.ui"):
        output_file = output_dir / f"{ui_file.stem}_ui.py"
        cmd = f"pyuic5 -x {ui_file} -o {output_file}"
        print(f"Converting {ui_file.name}...")
        subprocess.run(cmd, shell=True)
        print(f"✓ Created {output_file.name}")


if __name__ == "__main__":
    convert_ui_files()