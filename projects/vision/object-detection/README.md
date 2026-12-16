# Object detection

DETR detection with thresholded bounding boxes and portable visualization.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/vision/object-detection
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Image-Object-Detection](https://github.com/Jcortes416/Image-Object-Detection), blob `b4e3b5cfd84c5ddbb730bfca7bd0e2b079b4e54c`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
