"""Runs the notebooks from top to bottom and stops at the first error.

    python notebooks/run.py                 every notebook
    python notebooks/run.py 01 06           only these
    python notebooks/run.py --save 06       and keep the new output
"""

import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

HERE = Path(__file__).resolve().parent
KERNEL = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
          "language_info": {"name": "python"}}

save = "--save" in sys.argv
wanted = tuple(a for a in sys.argv[1:] if a != "--save")
paths = [p for p in sorted(HERE.glob("*.ipynb")) if not wanted or p.name.startswith(wanted)]
if not paths:
    sys.exit("no notebook starts with " + " or ".join(wanted))

for path in paths:
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=600, resources={"metadata": {"path": str(HERE)}}).execute()
    if save:
        notebook.metadata = KERNEL
        for cell in notebook.cells:
            cell.metadata.pop("execution", None)     # times of day would change on every run
        nbformat.write(notebook, path)
    print("ran", path.name, flush=True)
