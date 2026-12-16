# Zero-shot image classification

CLIP candidate-label ranking.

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

Original [Image-Classification-Zero-Shot-](https://github.com/Jcortes416/Image-Classification-Zero-Shot-), notebook blob `eb3d510f2cc61f87b9d1e20c8b319dc25addd362`.

- Removed stored outputs and metadata
- Removed inline pip installations
