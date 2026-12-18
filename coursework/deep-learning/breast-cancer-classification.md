# Breast-cancer classification | LSTM comparison

**Deep Learning (SCS 3546) · Jessie Cortes · Certification final project**

This educational case study used the [Wisconsin Diagnostic Breast Cancer dataset](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic) (569 records, 30 cell-nucleus measurements from fine-needle aspirates). I removed record IDs, encoded malignant as 1 and benign as 0, scaled features using training data, reshaped the 30 features for recurrent processing, and compared my four-layer LSTM with AI-assisted tuned variants.

## Saved historical results

| Configuration | Accuracy | Malignant precision | Malignant recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| **Student-designed LSTM** | **96.49%** | **0.958** | **0.958** | **0.958** |
| Claude Opus-3-assisted bidirectional LSTM | 95.32% | 0.957 | 0.930 | 0.943 |
| GPT-4-assisted LSTM | 95.32% | 0.944 | 0.944 | 0.944 |

The original model used four 50-unit LSTM layers, 0.2 dropout between layers, a sigmoid output, Adam and binary cross-entropy, 200 epochs and batch size 30. On the notebook's recorded split (398 train, 171 evaluation records), the student-designed model had the highest recorded accuracy, malignant recall and F1 among the three tried configurations. The original test loss was 0.1289.

**Evidence:** [Original saved notebook](Final%20Assignment/Breast_Cancer_FNA_RNN%202.2.ipynb), zero-based cells 13–20 (data and split), 29–39 (student model and outputs), 41–47 (Claude-assisted variant), 49–55 (GPT-4-assisted variant). [Benchmark ledger](../BENCHMARKS.md).

**Limitations:** the unseeded 70/30 split was reused as validation during training and model comparison, so the reported test scores are not independent estimates of generalization. Feature positions were treated as a sequence; there is no actual temporal ordering in this dataset. This is a student experiment, not a clinical model, and it has not been externally validated. The separately documented EfficientNetB3 image-classification/Gradio experiment has no verified numeric result in the reviewed archive; the tabular model is not an imaging diagnostic tool.

## Independent reproducible baseline

A newly executed, standalone CPU comparison uses the same public dataset bundled with scikit-learn, a seeded stratified 70/30 split (398 train, 171 held out) and five-fold stratified CV on training data only. Scaling is fit inside the pipeline; a model is selected by CV ROC-AUC before held-out evaluation.

| Model | CV ROC-AUC (mean) | Held-out accuracy | Held-out ROC-AUC | Malignant recall | Malignant F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Majority prior | 0.5000 | 62.57% | 0.5000 | 0.00% | 0.000 |
| **Logistic regression (CV-selected)** | **0.9926** | **97.08%** | **0.9975** | **93.75%** | **0.960** |
| MLP (32, 16 hidden units) | 0.9919 | 95.32% | 0.9825 | 89.06% | 0.934 |

Logistic regression's confusion counts were TN=106, FP=1, FN=4, TP=60. This is a new benchmark run, not the historical LSTM or a direct comparison against its unseeded split. Identical JSON results were observed in two independent executions using Python 3.12.16, NumPy 2.3.5 and scikit-learn 1.8.0.

```sh
python -m pip install numpy==2.3.5 scikit-learn==1.8.0
python coursework/deep-learning/breast-cancer-baseline.py
```

[Reproducible baseline script](breast-cancer-baseline.py) · [Recorded results (JSON)](breast-cancer-baseline-results.json). This is an educational benchmark on one public dataset and not evidence of clinical effectiveness.
