import argparse
import sys
import os
from .utils import summarize, summarize_selected

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="summarize-files",
        description="Summarize code/files by traversing directories or selecting explicit files."
    )
    sub = p.add_subparsers(dest="command", required=False)

    # --- crawl subcommand (default) ---
    crawl = sub.add_parser("crawl", help="Crawl a directory tree and collect files (default).")
    crawl.add_argument("path", nargs="?", default=os.getcwd(),
                       help="Start path (dir or file). Defaults to current working directory.")
    crawl.add_argument("-n", "--levels", type=int, default=1,
                       help="Depth levels to traverse (default: 1).")
    crawl.add_argument("-o", "--output", default="temp_summary_storage.txt",
                       help="Output file path (default: temp_summary_storage.txt).")
    crawl.add_argument("-m", "--mode", choices=["ignore", "allow"], default="ignore",
                       help="Filtering mode: 'ignore' skips listed extensions; 'allow' only includes listed extensions.")
    crawl.add_argument("--allow-ext", nargs="*", default=[],
                       help="Extensions to ALLOW (space-separated, e.g., --allow-ext .py .js). Used only when --mode allow.")
    crawl.add_argument("--ignore-ext", nargs="*", default=[],
                       help="Extensions to IGNORE in addition to sensible defaults.")
    crawl.add_argument("--ignore-dirs", nargs="*", default=[],
                       help="Directory names to ignore in addition to sensible defaults.")
    crawl.add_argument("--max-bytes", type=int, default=200_000,
                       help="Max bytes to read per file (default: 200000).")

    # --- select subcommand ---
    sel = sub.add_parser("select", help="Append or write only the specific files you pass.")
    sel.add_argument("files", nargs="+", help="List of file paths to include.")
    sel.add_argument("-o", "--output", default="temp_summary_storage.txt",
                     help="Output file path (default: temp_summary_storage.txt).")
    sel.add_argument("--append", action="store_true", help="Append to output instead of overwriting.")
    sel.add_argument("--max-bytes", type=int, default=200_000,
                     help="Max bytes to read per file (default: 200000).")

    # If no subcommand, default to crawl behavior
    p.set_defaults(command="crawl")
    return p

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "select":
        msg, code = summarize_selected(
            files=args.files,
            output_file=args.output,
            append=args.append,
            max_bytes=args.max_bytes
        )
    else:  # crawl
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
        print(f"Output: {getattr(args, 'output', 'temp_summary_storage.txt')}")
    sys.exit(0 if code < 400 else 1)

# Convenience entry for a separate command name
def main_select():
    # Route directly to the "select" subcommand if invoked as summarize-select
    main(["select", *sys.argv[1:]])
