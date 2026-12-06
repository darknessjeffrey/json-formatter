#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""json-formatter: validate and pretty-print a JSON file.

Problem: a JSON file is all on one line (or has a syntax error) and you
cannot read it or find what is wrong with it.
"""

import argparse
import json
import sys


def main():
    parser = argparse.ArgumentParser(
        description="Validate and pretty-print a JSON file.")
    parser.add_argument("file", help="JSON file to format")
    parser.add_argument("--indent", type=int, default=2,
                        help="indent spaces (default: 2)")
    parser.add_argument("--sort-keys", action="store_true",
                        help="sort object keys alphabetically")
    parser.add_argument("--in-place", action="store_true",
                        help="rewrite the file formatted instead of printing")
    args = parser.parse_args()

    try:
        with open(args.file, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON in {args.file}:", file=sys.stderr)
        print(f"  line {exc.lineno}, column {exc.colno}: {exc.msg}",
              file=sys.stderr)
        return 1

    text = json.dumps(data, indent=args.indent, ensure_ascii=False,
                      sort_keys=args.sort_keys) + "\n"
    if args.in_place:
        with open(args.file, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Formatted {args.file} in place.")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
