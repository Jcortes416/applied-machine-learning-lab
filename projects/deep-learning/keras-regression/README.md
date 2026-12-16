# Keras regression

CSV inputs absent; validation/test separation needs review.

## Reproduce locally

Use a separate Python 3.10/3.11 environment. From this directory:

```sh
python -m venv .venv
# Activate the environment for your OS.
python -m pip install -r requirements.txt
python -m jupyterlab Experiment.ipynb
```

**Status:** migrated, runtime unverified. Dependencies are proposed compatibility ranges; model/data downloads may be required. Set ML_ENABLE_UI=1 only for an intentional interactive demo; ML_ENABLE_REMOTE=1 only for intentional remote calls. For long-form speech use ML_AUDIO_FILE. No performance claims are made. Review model/data/tutorial licenses before redistribution.

## Provenance

Original [Deep-Learning-Using-Keras](https://github.com/Jcortes416/Deep-Learning-Using-Keras), notebook blob `18b8f6d07b9ce0a0a63ba9cb45ed2e1907fc763d`.

- Removed stored outputs and metadata
- Removed inline pip installations
