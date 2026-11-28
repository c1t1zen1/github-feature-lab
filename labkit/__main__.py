"""Command-line entry point: python -m labkit {slugify,bump} ..."""
import argparse
import sys

from . import __version__, bump, slugify


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="labkit", description="Tiny helpers used by the GitHub Feature Lab.")
    parser.add_argument("--version", action="version", version=f"labkit {__version__}")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_slug = sub.add_parser("slugify", help="turn text into a URL slug")
    p_slug.add_argument("text", nargs="+")
    p_bump = sub.add_parser("bump", help="bump a semantic version")
    p_bump.add_argument("version")
    p_bump.add_argument("part", nargs="?", default="patch", choices=["major", "minor", "patch"])
    args = parser.parse_args(argv)
    try:
        print(slugify(" ".join(args.text)) if args.cmd == "slugify" else bump(args.version, args.part))
    except ValueError as exc:
        print(f"labkit: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
