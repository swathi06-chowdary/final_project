"""
Small helper to check required Python packages and environment tools.
Run on Windows PowerShell or cmd:
    python scripts\check_requirements.py

It will test imports for `dlib` and `cv2` and advise installation commands.
"""
import sys
import platform
import shutil

REQUIRED = [
    ("dlib", "dlib"),
    ("cv2", "opencv-python (cv2)")
]

missing = []

for mod, name in REQUIRED:
    try:
        __import__(mod)
        print(f"OK: {name} (module '{mod}' imported)")
    except Exception as e:
        print(f"MISSING: {name} (module '{mod}' cannot be imported) -> {e.__class__.__name__}: {e}")
        missing.append((mod, name))

if not missing:
    print("\nAll required modules are installed.")
    sys.exit(0)

print("\nDetected missing modules. Guidance for Windows:")
py_ver = f"{sys.version_info.major}.{sys.version_info.minor}"
print(f" - Python version: {py_ver} ({platform.system()})")

# Check for basic tools
has_cl = shutil.which("cl") is not None
has_cmake = shutil.which("cmake") is not None

if not has_cmake:
    print(" - Note: 'cmake' not found in PATH. Installing cmake via pip may help when building dlib.")

print("\nSuggested install commands (pick one):")
print("1) Using pip (requires Build Tools + cmake on Windows):")
print("   python -m pip install --upgrade pip setuptools wheel")
print("   python -m pip install cmake")
print("   python -m pip install dlib opencv-python")

print("\n2) If pip build for dlib fails on Windows, use Anaconda/Miniconda (recommended):")
print("   conda create -n drowsiness python=3.9 -y")
print("   conda activate drowsiness")
print("   conda install -c conda-forge dlib opencv -y")

print("\n3) If you prefer prebuilt wheels (Windows), visit: https://www.lfd.uci.edu/~gohlke/pythonlibs/ and download a matching dlib wheel, then install with:")
print("   python -m pip install path\\to\\dlib‑<version>‑cp39‑cp39‑win_amd64.whl")

print("\nWindows-specific tips:")
print(" - Install Visual Studio Build Tools (C++). Search 'Visual Studio Build Tools' and include 'Desktop development with C++'.")
print(" - Ensure the same architecture (win_amd64) and Python ABI (cp39 for Python 3.9) when picking wheels.")

print("\nAfter installing, re-run this script to confirm imports.")

sys.exit(1)
