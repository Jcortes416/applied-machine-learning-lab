# Keras regression

The original CSV files are unavailable. Uses scikit-learn's bundled diabetes regression dataset as a reproducible substitute, comparing three dense architectures against a mean baseline. Test data is excluded from training and validation.

## Execution

Use Python 3.11 in a separate virtual environment. Install `requirements.txt`; CPU PyTorch wheels can be installed from https://download.pytorch.org/whl/cpu before the requirements. Speech recognition projects require espeak and ffmpeg. Run from the repository root:

```sh
python scripts/run_notebook.py projects/deep-learning/keras-regression
```

The runner executes a fresh kernel, fails on errors, and saves outputs under artifacts/. Model checkpoints are downloaded on first execution. The UI is opt-in; the deployment demo tests a loopback-only server and leaves the original hosted endpoint opt-in. This is a smoke experiment, not a performance benchmark.

**Validation:** pending successful recorded execution. See GitHub Actions for job results and notebook artifacts.

Original: [Jcortes416/Deep-Learning-Using-Keras](https://github.com/Jcortes416/Deep-Learning-Using-Keras), blob `18b8f6d07b9ce0a0a63ba9cb45ed2e1907fc763d`. Earlier notebook contents are preserved in the source repository and migration commit 85c8e61.
