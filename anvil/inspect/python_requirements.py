from pathlib import Path


def find_requirements(project_root: Path):
    req = project_root / "requirements.txt"
    if req.exists():
        return req
    return None
