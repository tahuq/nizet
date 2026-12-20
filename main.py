"""B64url pad checks for JSON Web Tokens (python, single file, no dependencies)"""
import argparse
import re
import sys

ALPHABET = re.compile(r"^[A-Za-z0-9_\-]*$")


def inspect_token(token):
    """Return a list of problems with the base64url form of each dot-separated segment."""
    problems = []
    for index, segment in enumerate(token.split("."), 1):
        if segment.endswith("="):
            problems.append(f"segment {index} carries '=' padding, which JWT forbids")
        body = segment.rstrip("=")
        if not ALPHABET.match(body):
            problems.append(f"segment {index} uses the standard base64 alphabet (+ or /) instead of - and _")
        if len(body) % 4 == 1:
            problems.append(f"segment {index} has length {len(body)} (mod 4 is 1), which no base64 data can have")
    return problems


def repair_token(token):
    """Strip padding and map + and / to - and _ ."""
    fixed = [seg.rstrip("=").replace("+", "-").replace("/", "_") for seg in token.split(".")]
    return ".".join(fixed)


def read_lines(path):
    with open(path, encoding="utf-8") as handle:
        return [line.strip() for line in handle if line.strip()]


def run(args: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="nizet", description="Check base64url padding in JWTs, one per line.")
    parser.add_argument("path")
    try:
        opts = parser.parse_args(args)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2
    try:
        tokens = read_lines(opts.path)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"nizet: cannot read {opts.path}: {exc}", file=sys.stderr)
        return 2
    failed = 0
    for number, token in enumerate(tokens, 1):
        for problem in inspect_token(token):
            print(f"token {number}: {problem}")
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
