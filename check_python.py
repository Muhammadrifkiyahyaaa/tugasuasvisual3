import sys
import subprocess

print("="*60)
print("PYTHON INFORMATION")
print("="*60)
print(f"Python Version: {sys.version}")
print(f"Python Path: {sys.executable}")
print(f"Platform: {sys.platform}")
print()

# Check pip
try:
    result = subprocess.run([sys.executable, '-m', 'pip', '--version'],
                          capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ pip: INSTALLED")
        print(f"   {result.stdout.strip()}")
    else:
        print("❌ pip: NOT WORKING")
except Exception as e:
    print(f"❌ pip: ERROR - {e}")

print()
print("="*60)
print("RECOMMENDATION:")
print("="*60)

if 'msys64' in sys.executable.lower():
    print("⚠️  You're using MSYS64 Python")
    print("   Consider installing Python from python.org for better compatibility")
    print("   OR install pip with: pacman -S mingw-w64-ucrt-x86_64-python-pip")
else:
    print("✅ You're using standard Python installation")