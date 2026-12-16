# Hugging Face Spaces integration

Tests a local BLIP caption endpoint via Gradio client; the original remote Space is opt-in and requires an available endpoint.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/deployment/hugging-face-spaces
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Hugging-Spaces-Deployment-API](https://github.com/Jcortes416/Hugging-Spaces-Deployment-API), blob `ef3b1349e0bdbf3f643ef44e0dca8d9dce0e7faf`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
