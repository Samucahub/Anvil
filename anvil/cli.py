import argparse
import sys
from anvil.core.detector import detect_project
from anvil.build.python_builder import build_python
from anvil.inspect.inspect import inspect_project


def main():
    parser = argparse.ArgumentParser(prog="anvil")

    subparsers = parser.add_subparsers(dest="command")

    build_parser = subparsers.add_parser("build")
    build_parser.add_argument("input", help="File or project directory")
    build_parser.add_argument(
        "--profile",
        choices=["debug", "release", "slim"],
        default="release",
        help="Build profile"
    )

    inspect_parser = subparsers.add_parser("inspect")
    inspect_parser.add_argument("input", help="File or project directory")

    reverse_parser = subparsers.add_parser("reverse")
    reverse_parser.add_argument("input", help="Executable file to reverse")

    # backward compatibility: anvil -b .
    parser.add_argument(
        "-b",
        "--build",
        dest="legacy_build",
        action="store_true",
        help=argparse.SUPPRESS
    )
    parser.add_argument(
        "legacy_input",
        nargs="?",
        help=argparse.SUPPRESS
    )

    args = parser.parse_args()

    # legacy mode
    if args.legacy_build:
        args.command = "build"
        args.input = args.legacy_input
        args.profile = "release"

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # ---- reverse NÃO usa detect_project ----
    if args.command == "reverse":
        from anvil.reverse.reverse import reverse_executable
        reverse_executable(args.input)
        sys.exit(0)

    # ---- build / inspect usam project detection ----
    try:
        project = detect_project(args.input)
    except FileNotFoundError as e:
        print(f"[anvil] error: {e}")
        sys.exit(2)
    except Exception as e:
        print("[anvil] unexpected error during project detection")
        print(f"[anvil] {e}")
        sys.exit(3)

    project["profile"] = getattr(args, "profile", "release")

    if args.command == "build":
        build_python(project)
    elif args.command == "inspect":
        inspect_project(project)
    else:
        parser.error("unknown command")

if __name__ == "__main__":
    main()
