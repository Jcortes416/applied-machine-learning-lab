# Long-form speech recognition

Creates more than 30 seconds of synthetic speech, transcribes using chunking and timestamps, and offers an optional local Gradio interface.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/audio/whisper-long-form
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Auto-Speech-Recognition-Whisper-Speech-to-Long-Text-Demo](https://github.com/Jcortes416/Auto-Speech-Recognition-Whisper-Speech-to-Long-Text-Demo), blob `77dfcdca6a16c54347499f8c56631acabc38e2d9`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
