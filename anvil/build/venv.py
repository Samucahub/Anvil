import subprocess
import sys
from pathlib import Path


def create_venv(path: Path):
    subprocess.check_call([sys.executable, "-m", "venv", str(path)])


def venv_python(venv_path: Path) -> Path:
    if sys.platform == "win32":
        return venv_path / "Scripts" / "python.exe"
    return venv_path / "bin" / "python"
