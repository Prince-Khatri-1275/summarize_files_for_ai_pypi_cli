import os
from typing import Iterable, Tuple, Set

DEFAULT_IGNORED_DIRS = {
    ".git", ".hg", ".svn",
    ".venv", "venv", "__pycache__",
    "node_modules", "dist", "build",
    ".mypy_cache", ".pytest_cache", ".ruff_cache",
    ".idea", ".vscode", ".cache", ".ipynb_checkpoints"
}

DEFAULT_IGNORED_EXTS = {
    # junk & temp
    ".pyc", ".pyo", ".log", ".lock", ".tmp", ".swp",
    # binaries & archives
    ".bin", ".exe", ".dll", ".so", ".dylib",
    ".zip", ".tar", ".gz", ".tgz", ".7z", ".rar",
    # media (usually not needed for code summary)
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".bmp", ".svg",
    # docs/big
    ".pdf", ".pptx", ".docx", ".xlsx",
    # env & misc
    ".env", ".db", ".sqlite", ".gitignore"
}

def _ensure_dir_for(file_path: str) -> None:
    parent = os.path.dirname(os.path.abspath(file_path))
    if parent:
        os.makedirs(parent, exist_ok=True)

def write_in_file(filename: str, data: str, mode: str = "w+") -> Tuple[str, int]:
    try:
        _ensure_dir_for(filename)
        with open(filename, mode=mode, encoding="utf-8") as f:
            f.write(f"{data}\n")
        return "Message: Successfully Saved", 201
    except Exception as e:
        return f"Error: {e}", 401

def _ext(path: str) -> str:
    return os.path.splitext(path)[1].lower()

def _should_skip_dir(dir_name: str, ignore_dirs: Set[str]) -> bool:
    return dir_name in ignore_dirs

def _should_include_file(path: str, *, mode: str, allow_exts: Set[str], ignore_exts: Set[str]) -> bool:
    ext = _ext(path)
    if mode == "allow":
        return ext in allow_exts if allow_exts else False
    return ext not in ignore_exts  # default & "ignore" mode

def _read_file(path: str, max_bytes: int) -> str:
    # Guard by size and be forgiving with encoding
    try:
        try:
            if os.path.getsize(path) > max_bytes:
                return ""
        except Exception:
            pass
        with open(path, "r", encoding="utf-8", errors="ignore") as d:
            return d.read(max_bytes)
    except Exception:
        return ""

def helper_function(
    currentPath,
    curr_level,
    data,
    *,
    mode="ignore",
    allow_exts=None,
    ignore_exts=None,
    ignore_dirs=None,
    max_bytes=200_000
):
    allow_exts = set(allow_exts or [])
    ignore_exts = set(ignore_exts or [])
    ignore_dirs = set(ignore_dirs or [])

    available = {}
    try:
        for entry in os.listdir(currentPath):
            full = os.path.join(currentPath, entry)
            try:
                if os.path.isdir(full):
                    if _should_skip_dir(entry, ignore_dirs):
                        continue
                    available[full] = curr_level + 1
                else:
                    if _should_include_file(full, mode=mode, allow_exts=allow_exts, ignore_exts=ignore_exts):
                        available[full] = curr_level + 1
            except Exception:
                continue
    except NotADirectoryError:
        # It's a file: read and append content
        content = _read_file(currentPath, max_bytes)
        if content:
            data += f"{currentPath}:-\n{content}\n"
    return available, data

def summarize(
    start_path,
    n_levels=1,
    output_file="temp_summary_storage.txt",
    *,
    mode="ignore",
    allow_exts=None,
    ignore_exts=None,
    ignore_dirs=None,
    max_bytes=200_000
):
    allow_exts = set(allow_exts or [])
    ignore_exts = set(DEFAULT_IGNORED_EXTS) | set(ignore_exts or [])
    ignore_dirs = set(DEFAULT_IGNORED_DIRS) | set(ignore_dirs or [])

    desiredDirectoryPath = os.path.abspath(start_path)
    available = {desiredDirectoryPath: 0}
    data = "{\n"

    while available:
        id_path, id_level = available.popitem()
        if id_level >= n_levels:
            continue

        new_dirs, data = helper_function(
            id_path,
            id_level,
            data,
            mode=mode,
            allow_exts=allow_exts,
            ignore_exts=ignore_exts,
            ignore_dirs=ignore_dirs,
            max_bytes=max_bytes
        )
        available.update(new_dirs)

    data += "\n}"
    return write_in_file(output_file, data, mode="w+")

def summarize_selected(
    files: Iterable[str],
    output_file="temp_summary_storage.txt",
    *,
    append=False,
    max_bytes=200_000
):
    """Append or write the contents of specific files (exactly the ones you pass)."""
    data = ""
    for p in files:
        ap = os.path.abspath(p)
        if os.path.isdir(ap):
            # If a dir sneaks in, just note and continue
            data += f"# Skipped directory: {ap}\n"
            continue
        content = _read_file(ap, max_bytes)
        if content:
            data += f"{ap}:-\n{content}\n"
        else:
            data += f"# Skipped/unreadable or empty: {ap}\n"
    mode = "a+" if append else "w+"
    return write_in_file(output_file, data, mode=mode)
