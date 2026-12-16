# Speech transcription

Transcribes a locally generated synthetic speech fixture with explicit sample rate; no private audio or external dataset required.

## Notebooks

- [Experiment.ipynb](Experiment.ipynb): restored full original-style exploration (not the abbreviated smoke test). Historical source and newer validation are distinct.
- [Original 2024–2025 notebook with saved outputs](https://github.com/Jcortes416/Auto-Speech-Recognition-with-Whisper/blob/1e89f3d18cf3ee6d1d513c42d8ff87955a9aa1ef/Auto%20Speech%20Recgnition%20(Whisper%20Speech%20to%20Text).ipynb): original historical Git revision, including its original execution evidence where recorded.
- [SmokeTest.ipynb](SmokeTest.ipynb): isolated modern reproducibility check; it does not replace the original experiment.
- [Executed smoke notebook and evidence](../../../../evidence/audio/whisper-transcription/executed.ipynb) (available after CI publication).

## Verification

First CI run: [failed; fix applied, retest pending](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49717030621). Smoke results are not a full rerun of the historical notebook. Original datasets and dependencies may differ. Use Python 3.11 and the project requirements for the smoke test. Historical environment and output rights require review before publication.

```sh
python scripts/run_notebook.py projects/audio/whisper-transcription
```
