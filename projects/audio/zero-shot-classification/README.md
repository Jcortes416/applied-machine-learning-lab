# Zero-shot audio classification

CLAP ranking for a synthetic sine tone; verifies score range and candidate coverage, not classification accuracy.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/audio/zero-shot-classification
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Zero-Shot-Audio-Classification](https://github.com/Jcortes416/Zero-Shot-Audio-Classification), blob `5866a944ab80cd8dcf1a8f5c7c7d402fc8c4ab0c`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
