import argparse
import sys
from .utils import summarize_selected

def main():
    parser = argparse.ArgumentParser(
        prog="summarize-select",
        description="Write/append ONLY the specific files you pass."
    )
    parser.add_argument("files", nargs="+", help="File paths to include.")
    parser.add_argument("-o", "--output", default="temp_summary_storage.txt",
                        help="Output file path (default: temp_summary_storage.txt).")
    parser.add_argument("--append", action="store_true",
                        help="Append to output instead of overwriting.")
    parser.add_argument("--max-bytes", type=int, default=200_000,
                        help="Max bytes to read per file (default: 200000).")

    args = parser.parse_args()

    msg, code = summarize_selected(
        files=args.files,
        output_file=args.output,
        append=args.append,
        max_bytes=args.max_bytes
    )
    print(msg)
    if code < 400:
        print(f"Output: {args.output}")
    sys.exit(0 if code < 400 else 1)
