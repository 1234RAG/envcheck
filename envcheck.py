#!/usr/bin/env python3
"""CLI validator to compare .env files against .env.example templates."""

import argparse
import sys
from pathlib import Path


def parse_env_file(file_path: str) -> dict[str, str]:
    """Parse KEY=VALUE pairs from an env file, ignoring comments and blank lines."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not path.is_file():
        raise IsADirectoryError(f"Expected a file, got a directory: {file_path}")

    env_vars: dict[str, str] = {}
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()

    for line_num, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"Invalid syntax in {file_path} at line {line_num}: '{raw_line}'")

        key, value = line.split("=", 1)
        key = key.strip()
        if not key:
            raise ValueError(f"Empty variable name in {file_path} at line {line_num}")

        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]

        env_vars[key] = value

    return env_vars


def validate_env(actual: dict[str, str], template: dict[str, str]) -> dict[str, list[str]]:
    """Compare actual .env variables against template keys."""
    missing = sorted(key for key in template if key not in actual)
    empty = sorted(key for key in template if key in actual and actual[key] == "")
    extra = sorted(key for key in actual if key not in template)
    return {"missing": missing, "empty": empty, "extra": extra}


def format_report(report: dict[str, list[str]], strict: bool = False) -> tuple[str, bool]:
    """Format validation results and return (text_report, is_valid)."""
    lines: list[str] = []

    if report["missing"]:
        lines.append(f"MISSING ({len(report['missing'])}): {', '.join(report['missing'])}")
    if report["empty"]:
        lines.append(f"EMPTY   ({len(report['empty'])}): {', '.join(report['empty'])}")
    if report["extra"]:
        lines.append(f"EXTRA   ({len(report['extra'])}): {', '.join(report['extra'])}")

    has_errors = bool(report["missing"] or report["empty"] or (strict and report["extra"]))
    if not lines:
        return "OK: .env matches .env.example with no missing or empty variables.", True

    status = "FAILED" if has_errors else "PASSED (with warnings)"
    lines.insert(0, f"Validation {status}:")
    return "\n".join(lines), not has_errors


def build_parser() -> argparse.ArgumentParser:
    """Build CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="envcheck",
        description="Validate a .env file against a .env.example template.",
    )
    parser.add_argument("--env", default=".env", help="Path to the .env file (default: .env)")
    parser.add_argument(
        "--example",
        default=".env.example",
        help="Path to the template file (default: .env.example)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail validation if extra keys not in .env.example are present",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        template_vars = parse_env_file(args.example)
        actual_vars = parse_env_file(args.env)
        report = validate_env(actual_vars, template_vars)
        output, is_valid = format_report(report, strict=args.strict)
        print(output)
        return 0 if is_valid else 1
    except (FileNotFoundError, IsADirectoryError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
