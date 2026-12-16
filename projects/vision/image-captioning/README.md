# Image captioning

BLIP captioning of the bundled scikit-image astronaut photograph (NASA); no external image URL.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/vision/image-captioning
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Image-Caption](https://github.com/Jcortes416/Image-Caption), blob `788b50abca226355d6b035e1cbe409cadb9d4858`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
