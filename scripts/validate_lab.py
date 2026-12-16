"""Offline structural validation, including Python syntax."""
import ast
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
projects = json.loads((root / "manifest.json").read_text())["projects"]
assert len(projects) == 17 and len({p["path"] for p in projects}) == 17
for p in projects:
    folder = root / p["path"]
    assert all((folder / f).is_file() for f in ["README.md","requirements.txt","Experiment.ipynb","SmokeTest.ipynb"])
    nb = json.loads((folder / "SmokeTest.ipynb").read_text())
    assert nb["nbformat"] == 4 and len(p["source_blob_sha"]) == 40
    for c in nb["cells"]:
        if c["cell_type"] == "code":
            assert c["outputs"] == [] and c["execution_count"] is None
            ast.parse("".join(c["source"]),filename=str(folder))
print("17 smoke notebook structures and Python syntax validated; no inference performed.")
