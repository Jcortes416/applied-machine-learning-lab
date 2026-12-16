# Zero-shot audio classification

CLAP ranking for a synthetic sine tone; verifies score range and candidate coverage, not classification accuracy.

## Notebooks

- [Experiment.ipynb](Experiment.ipynb): restored full original-style exploration (not the abbreviated smoke test). Historical source and newer validation are distinct.
- [Original 2024–2025 notebook with saved outputs](https://github.com/Jcortes416/Zero-Shot-Audio-Classification/blob/c97400d1a46ec9c5fd3ca40e023d12297754dd10/Audio%20Classsification%20(Zero%20Shot).ipynb): original historical Git revision, including its original execution evidence where recorded.
- [SmokeTest.ipynb](SmokeTest.ipynb): isolated modern reproducibility check; it does not replace the original experiment.
- [Executed smoke notebook and evidence](../../../../evidence/audio/zero-shot-classification/executed.ipynb) (available after CI publication).

## Verification

First CI run: [failed; fix applied, retest pending](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49717030621). Smoke results are not a full rerun of the historical notebook. Original datasets and dependencies may differ. Use Python 3.11 and the project requirements for the smoke test. Historical environment and output rights require review before publication.

```sh
python scripts/run_notebook.py projects/audio/zero-shot-classification
```
