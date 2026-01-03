import tomllib
from pathlib import Path


def load_anvil_config(root: Path):
    cfg = root / "anvil.toml"
    if not cfg.exists():
        return {}

    return tomllib.loads(cfg.read_text())
