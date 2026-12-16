# Speech transcription

Transcribes a locally generated synthetic speech fixture with explicit sample rate; no private audio or external dataset required.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/audio/whisper-transcription
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Auto-Speech-Recognition-with-Whisper](https://github.com/Jcortes416/Auto-Speech-Recognition-with-Whisper), blob `c122e451fcd18fd99bc14f49e70cdc0e042ef2f1`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
