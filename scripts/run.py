import argparse
import json
from pathlib import Path
import sys

from project import run


def main():
    parser = argparse.ArgumentParser(description=run.__doc__)
    parser.add_argument("input", type=Path, help="JSON job file")
    args = parser.parse_args()
    try:
        job = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(job, dict):
            raise ValueError("input must be a JSON object")
        result = run(job, args.input.resolve().parent)
        print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError, EOFError, OverflowError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
