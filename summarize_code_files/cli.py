# summarize_code_files/cli.py
import argparse
import sys
from .utils import summarize

def main():
    parser = argparse.ArgumentParser(
        description="Summarize code/files by traversing directories up to N levels."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Start path (directory or file). Defaults to current directory."
    )
    parser.add_argument(
        "-n", "--levels",
        type=int,
        default=1,
        help="Depth levels to traverse (default: 1)."
    )
    args = parser.parse_args()

    msg, code = summarize(args.path, n_levels=args.levels)
    print(msg)
    # Optionally tell the user where the file is:
    if code < 400:
        print("Output: temp_summary_storage.txt")

    # Exit status: treat 4xx/5xx as failure
    sys.exit(0 if code < 400 else 1)
