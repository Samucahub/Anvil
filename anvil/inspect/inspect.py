from anvil.inspect.python_imports import extract_imports
from anvil.inspect.python_requirements import find_requirements
from anvil.inspect.requirements_parse import parse_requirements
from anvil.inspect.hidden_imports import generate_hidden_imports
from anvil.inspect.anvil_config import load_anvil_config


def inspect_project(project):
    root = project["root"]
    entry = project["entrypoint"]

    print("[anvil] inspection report")
    print(f"[anvil] root: {root}")
    print(f"[anvil] entrypoint: {entry}")

    imports = extract_imports(entry)
    print(f"[anvil] detected imports: {len(imports)}")

    requirements = find_requirements(root)
    declared = set()

    if requirements:
        declared = parse_requirements(requirements)
        print(f"[anvil] declared dependencies: {len(declared)}")
    else:
        print("[anvil] no requirements.txt found")

    hidden = generate_hidden_imports(imports, declared)
    if hidden:
        print("[anvil] hidden imports required:")
        for h in sorted(hidden):
            print(f"  - {h}")
    else:
        print("[anvil] no hidden imports needed")

    config = load_anvil_config(root)
    assets = config.get("assets", {}).get("files", [])

    if assets:
        print("[anvil] bundled assets:")
        for a in assets:
            print(f"  - {a}")
    else:
        print("[anvil] no assets declared")

    print("[anvil] inspection complete")
