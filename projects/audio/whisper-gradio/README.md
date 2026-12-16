# Speech recognition UI

Tests the Whisper callback and creates a Gradio upload/microphone UI; server launch is explicit opt-in.

## Notebooks

- [Experiment.ipynb](Experiment.ipynb): restored full original-style exploration (not the abbreviated smoke test). Historical source and newer validation are distinct.
- [Original 2024–2025 notebook with saved outputs](https://github.com/Jcortes416/Auto-Speech-Recognition-Whisper-Speech-to-Text-with-DEMO/blob/1042d113006ad4dff4bf8018f8a6911e33af1da0/Auto%20Speech%20Recognition%20(Whisper%20Speech%20to%20Text)%20with%20DEMO.ipynb): original historical Git revision, including its original execution evidence where recorded.
- [SmokeTest.ipynb](SmokeTest.ipynb): isolated modern reproducibility check; it does not replace the original experiment.
- [Executed smoke notebook and evidence](../../../../evidence/audio/whisper-gradio/executed.ipynb) (available after CI publication).

## Verification

First CI run: [failed; fix applied, retest pending](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49717030621). Smoke results are not a full rerun of the historical notebook. Original datasets and dependencies may differ. Use Python 3.11 and the project requirements for the smoke test. Historical environment and output rights require review before publication.

```sh
python scripts/run_notebook.py projects/audio/whisper-gradio
```
