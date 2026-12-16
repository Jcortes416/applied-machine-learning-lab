# Hugging Face Spaces integration

Gradio local UI and remote client; service availability unverified.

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

Original [Hugging-Spaces-Deployment-API](https://github.com/Jcortes416/Hugging-Spaces-Deployment-API), notebook blob `ef3b1349e0bdbf3f643ef44e0dca8d9dce0e7faf`.

- Removed stored outputs and metadata
- Removed inline pip installations
- Gradio UI launch opt-in
- Remote inference opt-in
