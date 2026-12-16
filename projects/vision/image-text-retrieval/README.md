# Image-text matching

BLIP single-pair matching, not a retrieval benchmark.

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

Original [Image-Retrieval](https://github.com/Jcortes416/Image-Retrieval), notebook blob `08df2f013778bcecdd902c03ee69e389caca7429`.

- Removed stored outputs and metadata
- Removed inline pip installations
