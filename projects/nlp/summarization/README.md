# Text summarization

BART abstractive generation, direct model API; nonempty result is a smoke check, not factuality evaluation.

## Notebooks

- [Experiment.ipynb](Experiment.ipynb): restored full original-style exploration (not the abbreviated smoke test). Historical source and newer validation are distinct.
- [Original 2024–2025 notebook with saved outputs](https://github.com/Jcortes416/Summarizer/blob/e294a4c4617053f0c20bc8bbb0beaed19c0e2942/Summerizer.ipynb): original historical Git revision, including its original execution evidence where recorded.
- [SmokeTest.ipynb](SmokeTest.ipynb): isolated modern reproducibility check; it does not replace the original experiment.
- [Executed smoke notebook and evidence](../../../../evidence/nlp/summarization/executed.ipynb) (available after CI publication).

## Verification

First CI run: [passed](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49717030621). Smoke results are not a full rerun of the historical notebook. Original datasets and dependencies may differ. Use Python 3.11 and the project requirements for the smoke test. Historical environment and output rights require review before publication.

```sh
python scripts/run_notebook.py projects/nlp/summarization
```
