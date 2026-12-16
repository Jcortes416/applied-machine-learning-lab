"""Publish real executed smoke notebooks, preserving the historical notebook cells."""
import copy
import json
import os
from pathlib import Path
import nbformat
ROOT = Path(__file__).resolve().parents[1]
projects = json.loads((ROOT / "manifest.json").read_text())["projects"]
run_id = os.environ["GITHUB_RUN_ID"]
repo = os.environ["GITHUB_REPOSITORY"]
run_url = f"https://github.com/{repo}/actions/runs/{run_id}"
summary = []
for p in projects:
    rel = Path(p["path"]).relative_to("projects")
    folder = ROOT / p["path"]
    matches = list((ROOT / "downloaded").glob(f"*/{rel}/result.json"))
    if not matches:
        summary.append({"project":p["path"],"status":"no-execution-artifact"})
        continue
    result_path = matches[0]
    result = json.loads(result_path.read_text())
    if result.get("commit") != os.environ["GITHUB_SHA"]:
        raise ValueError(f"Wrong commit evidence: {p['path']}")
    executed = nbformat.read(result_path.parent / "executed.ipynb", as_version=4)
    target = ROOT / "evidence" / rel
    target.mkdir(parents=True, exist_ok=True)
    nbformat.write(executed, target / "executed.ipynb")
    (target / "result.json").write_text(json.dumps(result, indent=2)+"\n")
    freeze = result_path.parent.parents[1] / "packages.txt"
    if freeze.exists():
        (target / "packages.txt").write_text(freeze.read_text())
    original = nbformat.read(folder / "Experiment.ipynb", as_version=4)
    original.cells = [c for c in original.cells if not c.metadata.get("ci_evidence")]
    marker = nbformat.v4.new_markdown_cell(
        f"## Reproducibility evidence — CI run {run_id}\n\n"
        f"**{result['status'].upper()}** · [Run logs]({run_url}) · commit `{result['commit']}` · {result['seconds']} s.\n\n"
        "The following cells are from a separate modern smoke test. They show actual outputs from that run, not a rerun of the historical cells above. "
        "Any errors are preserved. Full execution evidence is in the repository's evidence directory.")
    marker.metadata["ci_evidence"] = True
    original.cells.append(marker)
    for index, cell in enumerate(executed.cells):
        if cell.cell_type != "code":
            continue
        c = copy.deepcopy(cell)
        c["id"] = f"ci-{run_id}-{index}"
        c.metadata["ci_evidence"] = True
        original.cells.append(c)
    nbformat.write(original, folder / "Experiment.ipynb")
    summary.append({"project":p["path"],"status":result["status"],"seconds":result["seconds"],"commit":result["commit"]})
(ROOT / "evidence" / "run-summary.json").write_text(json.dumps({"run_id":run_id,"url":run_url,"projects":summary},indent=2)+"\n")
