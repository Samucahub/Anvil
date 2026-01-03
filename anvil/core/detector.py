from pathlib import Path


def detect_project(path_str):
    path = Path(path_str).resolve()

    if not path.exists():
        raise FileNotFoundError(f"input not found: {path}")

    if path.is_file() and path.suffix == ".py":
        return {
            "language": "python",
            "entrypoint": path,
            "root": path.parent
        }

    if path.is_dir():
        for candidate in ("main.py", "__main__.py"):
            p = path / candidate
            if p.exists():
                return {
                    "language": "python",
                    "entrypoint": p,
                    "root": path
                }

        raise RuntimeError("no python entrypoint found")

    raise RuntimeError("unsupported input type")
