# summarize_code_files

A tiny CLI to **collect code/text snippets** from your project into a single file for sharing/debugging with your AI helper.

## Why
- Quickly gather relevant code without dumping your entire repo.
- Smart defaults skip large/binary/junk files and noisy folders like `.venv`, `node_modules`, etc.
- Two workflows:
  - **crawl** a directory, filtered by extensions/ignores
  - **select** exactly the files you want (append or overwrite)

## Install (local dev)
```bash
python setup.py sdist bdist_wheel
pip install --upgrade dist/*.whl
