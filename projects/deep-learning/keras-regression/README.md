# Keras regression

The modern smoke test was created before the original CSV files were uploaded. It uses scikit-learn's bundled diabetes regression dataset as a reproducible substitute, comparing three dense architectures against a mean baseline. Test data is excluded from training and validation.

A subsequent coursework upload contains the original assignment files and saved historical metrics. See the [coursework benchmark ledger](../../../coursework/BENCHMARKS.md#neural-network-regression) for the historical results and reporting discrepancies; the smoke test remains a separate substitute-dataset experiment.

## Notebooks

- [Experiment.ipynb](Experiment.ipynb): restored full original-style exploration (not the abbreviated smoke test). Historical source and newer validation are distinct.
- [Original 2024–2025 notebook with saved outputs](https://github.com/Jcortes416/Deep-Learning-Using-Keras/blob/0ab0973155dcf01fc03ea36d03feb9d261f2af67/Deep%20Learning%20Using%20Keras.ipynb): original historical Git revision, including its original execution evidence where recorded.
- [SmokeTest.ipynb](SmokeTest.ipynb): isolated modern reproducibility check; it does not replace the original experiment.
- [Executed smoke notebook and evidence](../../../evidence/deep-learning/keras-regression/executed.ipynb) (available after CI publication).

## Verification

First CI run: [passed](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49717030621). Smoke results are not a full rerun of the historical notebook. Original datasets and dependencies may differ. Use Python 3.11 and the project requirements for the smoke test. Historical environment and output rights require review before publication.

```sh
python scripts/run_notebook.py projects/deep-learning/keras-regression
```
