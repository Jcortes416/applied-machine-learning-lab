"""Execute one notebook from a clean kernel; preserve evidence even on failure."""
import argparse
import json
import os
import platform
import sys
import time
from pathlib import Path
from importlib.metadata import version, PackageNotFoundError
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("project")
args = parser.parse_args()
manifest = json.loads((ROOT / "manifest.json").read_text())["projects"]
if args.project not in {p["path"] for p in manifest}:
    parser.error("Unknown project")
project = ROOT / args.project
out = ROOT / "artifacts" / args.project.removeprefix("projects/")
out.mkdir(parents=True,exist_ok=True)
nb = nbformat.read(project/"Experiment.ipynb",as_version=4)
nbformat.validate(nb)
os.environ.setdefault("GRADIO_ANALYTICS_ENABLED","False")
os.environ.setdefault("TOKENIZERS_PARALLELISM","false")
os.environ["ML_ENABLE_UI"]="0"
os.environ["ML_ENABLE_REMOTE"]="0"
start = time.monotonic()
report = {"project":args.project,"status":"failed","python":sys.version,
          "platform":platform.platform(),"commit":os.environ.get("GITHUB_SHA","local")}
try:
    NotebookClient(nb,timeout=900,kernel_name="python3",allow_errors=False,
                   resources={"metadata":{"path":str(project)}}).execute()
    report["status"]="passed"
except Exception as exc:
    report["error"]=f"{type(exc).__name__}: {str(exc)[-3000:]}"
    raise
finally:
    report["seconds"]=round(time.monotonic()-start,2)
    report["packages"]={}
    for name in ["torch","transformers","tensorflow-cpu","sentence-transformers","gradio","numpy"]:
        try:
            report["packages"][name]=version(name)
        except PackageNotFoundError:
            pass
    nbformat.write(nb,out/"executed.ipynb")
    (out/"result.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
