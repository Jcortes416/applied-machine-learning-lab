import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
projects = json.loads((root / "manifest.json").read_text(encoding="utf-8"))["projects"]
assert len(projects) == 17
assert len({p["path"] for p in projects}) == 17
for p in projects:
    d = root / p["path"]
    for name in ("README.md", "requirements.txt", "Experiment.ipynb"):
        assert (d / name).is_file(), d / name
    nb = json.loads((d / "Experiment.ipynb").read_text(encoding="utf-8"))
    assert nb["nbformat"] == 4 and nb["cells"]
    assert len(p["source_blob_sha"]) == 40
    for c in nb["cells"]:
        if c["cell_type"] == "code":
            assert c["outputs"] == [] and c["execution_count"] is None
print("Validated 17 project structures; no model execution.")
