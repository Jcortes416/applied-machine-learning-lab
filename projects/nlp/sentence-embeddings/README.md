# Sentence embeddings

MiniLM semantic similarity with a positive and unrelated comparison; smoke assertion on ranking.

## Notebooks

- [Experiment.ipynb](Experiment.ipynb): restored full original-style exploration (not the abbreviated smoke test). Historical source and newer validation are distinct.
- [Original 2024–2025 notebook with saved outputs](https://github.com/Jcortes416/Sentence-Embedding/blob/42b4d4c33414ad3662b049553e78774553f9d94a/Sentence%20Embedding.ipynb): original historical Git revision, including its original execution evidence where recorded.
- [SmokeTest.ipynb](SmokeTest.ipynb): isolated modern reproducibility check; it does not replace the original experiment.
- [Executed smoke notebook and evidence](../../../../evidence/nlp/sentence-embeddings/executed.ipynb) (available after CI publication).

## Verification

First CI run: [passed](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49717030621). Smoke results are not a full rerun of the historical notebook. Original datasets and dependencies may differ. Use Python 3.11 and the project requirements for the smoke test. Historical environment and output rights require review before publication.

```sh
python scripts/run_notebook.py projects/nlp/sentence-embeddings
```
