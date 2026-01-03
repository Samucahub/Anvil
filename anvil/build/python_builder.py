import subprocess
import sys
import platform
from pathlib import Path

from anvil.build.venv import create_venv, venv_python
from anvil.inspect.python_requirements import find_requirements
from anvil.inspect.requirements_parse import parse_requirements
from anvil.inspect.python_imports import extract_imports
from anvil.inspect.hidden_imports import generate_hidden_imports
from anvil.inspect.anvil_config import load_anvil_config


def build_python(project):
    root = project["root"]
    entry = project["entrypoint"]
    profile = project.get("profile", "release")
    system = platform.system().lower()

    build_dir = root / ".anvil_build"
    dist_dir = root / "dist" / "anvil"
    venv_dir = build_dir / "venv"

    print(f"[anvil] target: {system}")
    print("[anvil] language: python")
    print(f"[anvil] entrypoint: {entry}")
    print(f"[anvil] profile: {profile}")

    build_dir.mkdir(exist_ok=True)
    dist_dir.mkdir(parents=True, exist_ok=True)

    print("[anvil] creating isolated build environment")
    create_venv(venv_dir)
    python = venv_python(venv_dir)

    try:
        print("[anvil] installing pyinstaller")
        subprocess.check_call([python, "-m", "pip", "install", "--quiet", "pyinstaller"])

        requirements = find_requirements(root)
        declared = set()

        if requirements:
            print(f"[anvil] installing dependencies from {requirements.name}")
            subprocess.check_call([
                python,
                "-m",
                "pip",
                "install",
                "--quiet",
                "-r",
                str(requirements)
            ])
            declared = parse_requirements(requirements)
        else:
            print("[anvil] no requirements.txt found")

        imports = extract_imports(entry)
        missing = imports - declared - {"sys", "os", "platform"}

        if missing:
            print("[anvil] warning: imports not declared in requirements.txt")
            for m in sorted(missing):
                print(f"  - {m}")

        hidden_imports = generate_hidden_imports(imports, declared)
        if hidden_imports:
            print("[anvil] adding hidden imports:")
            for h in sorted(hidden_imports):
                print(f"  - {h}")

        config = load_anvil_config(root)
        assets = config.get("assets", {}).get("files", [])

        print("[anvil] building executable")

        cmd = [
            python,
            "-m",
            "PyInstaller",
            "--onefile",
            "--distpath", str(dist_dir),
            "--workpath", str(build_dir / "work"),
            "--specpath", str(build_dir),
        ]

        if profile == "debug":
            cmd.append("--debug=all")

        if profile in ("release", "slim"):
            cmd.append("--strip")

        if profile == "slim":
            cmd.append("--noupx")

        for h in hidden_imports:
            cmd.extend(["--hidden-import", h])

        sep = ";" if system == "windows" else ":"
        for asset in assets:
            src = root / asset
            cmd.extend(["--add-data", f"{src}{sep}{asset}"])

        cmd.append(str(entry))

        subprocess.check_call(cmd)

        print(f"[anvil] output ready at: {dist_dir}")

    except subprocess.CalledProcessError as e:
        print("[anvil] build failed")
        print(f"[anvil] command: {e.cmd}")
        sys.exit(e.returncode)
