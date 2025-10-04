import argparse
import os
import sys
from .utils import summarize

def main():
    parser = argparse.ArgumentParser(
        prog="summarize-files",
        description="Crawl a directory and collect code/text into one file."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=os.getcwd(),
        help="Start path (dir or file). Defaults to current working directory."
    )
    parser.add_argument("-n", "--levels", type=int, default=1,
                        help="Depth levels to traverse (default: 1).")
    parser.add_argument("-o", "--output", default="temp_summary_storage.txt",
                        help="Output file path (default: temp_summary_storage.txt).")
    parser.add_argument("-m", "--mode", choices=["ignore", "allow"], default="ignore",
                        help="Filtering mode: 'ignore' skips listed extensions; 'allow' only includes listed extensions.")
    parser.add_argument("--allow-ext", nargs="*", default=[],
                        help="Extensions to ALLOW (e.g., --allow-ext .py .js). Used only when --mode allow.")
    parser.add_argument("--ignore-ext", nargs="*", default=[],
                        help="Extensions to IGNORE in addition to sensible defaults.")
    parser.add_argument("--ignore-dirs", nargs="*", default=[],
                        help="Directory names to ignore in addition to sensible defaults.")
    parser.add_argument("--max-bytes", type=int, default=200_000,
                        help="Max bytes to read per file (default: 200000).")

    args = parser.parse_args()

    msg, code = summarize(
        args.path,
        n_levels=args.levels,
        output_file=args.output,
        mode=args.mode,
        allow_exts=args.allow_ext,
        ignore_exts=args.ignore_ext,
        ignore_dirs=args.ignore_dirs,
        max_bytes=args.max_bytes
    )
    print(msg)
    if code < 400:
        print(f"Output: {args.output}")
    sys.exit(0 if code < 400 else 1)
