# Speech recognition UI

Tests the Whisper callback and creates a Gradio upload/microphone UI; server launch is explicit opt-in.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/audio/whisper-gradio
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Auto-Speech-Recognition-Whisper-Speech-to-Text-with-DEMO](https://github.com/Jcortes416/Auto-Speech-Recognition-Whisper-Speech-to-Text-with-DEMO), blob `2c90b52030ece4a2065c00d25d069c628ecd6e54`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
