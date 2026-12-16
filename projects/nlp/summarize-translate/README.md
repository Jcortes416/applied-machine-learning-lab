# Summarization and translation

BART summary feeds NLLB translation, rather than translating the original passage.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/nlp/summarize-translate
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Summarizer-to-Translation-Combo](https://github.com/Jcortes416/Summarizer-to-Translation-Combo), blob `375b8b5f6030315d929b968e3852d6009b382406`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
