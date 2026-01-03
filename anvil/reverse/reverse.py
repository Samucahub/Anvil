from pathlib import Path


def reverse_executable(path_str):
    path = Path(path_str)

    if not path.exists():
        print(f"[anvil] error: file not found: {path}")
        return

    if not path.is_file():
        print(f"[anvil] error: not a file: {path}")
        return

    print("[anvil] reverse build (experimental)")
    print("[anvil] best-effort reconstruction")
    print("[anvil] source fidelity is NOT guaranteed")

    if path.suffix.lower() != ".exe":
        print("[anvil] unsupported format (only .exe for now)")
        return

    if is_pyinstaller_exe(path):
        print("[anvil] detected PyInstaller executable")
        print("[anvil] extraction phase: pending")
    else:
        print("[anvil] unknown executable format")
        print("[anvil] reverse build aborted")

def is_pyinstaller_exe(path: Path) -> bool:
    try:
        data = path.read_bytes()
    except Exception:
        return False

    signatures = [
        b"PyInstaller",
        b"pyi-windows-manifest-filename",
        b"MEIPASS"
    ]

    return any(sig in data for sig in signatures)
