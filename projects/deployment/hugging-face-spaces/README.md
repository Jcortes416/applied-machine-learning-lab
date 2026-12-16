# Hugging Face Spaces integration

Tests a local BLIP caption endpoint via Gradio client; the original remote Space is opt-in and requires an available endpoint.

## Notebooks

- [Experiment.ipynb](Experiment.ipynb): restored full original-style exploration (not the abbreviated smoke test). Historical source and newer validation are distinct.
- [Original 2024–2025 notebook with saved outputs](https://github.com/Jcortes416/Hugging-Spaces-Deployment-API/blob/cb35c85665cfad6fde050e3f43ec9024c4ad2919/Hugging%20Spaces%20Deployment%20API.ipynb): original historical Git revision, including its original execution evidence where recorded.
- [SmokeTest.ipynb](SmokeTest.ipynb): isolated modern reproducibility check; it does not replace the original experiment.
- [Executed smoke notebook and evidence](../../../../evidence/deployment/hugging-face-spaces/executed.ipynb) (available after CI publication).

## Verification

First CI run: [passed](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49717030621). Smoke results are not a full rerun of the historical notebook. Original datasets and dependencies may differ. Use Python 3.11 and the project requirements for the smoke test. Historical environment and output rights require review before publication.

```sh
python scripts/run_notebook.py projects/deployment/hugging-face-spaces
```
