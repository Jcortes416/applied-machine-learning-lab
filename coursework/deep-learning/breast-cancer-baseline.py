"""Independent, educational baseline for the WDBC coursework (not the original LSTM).
Run: python coursework/deep-learning/breast-cancer-baseline.py
Dependencies: numpy, scipy, scikit-learn. No downloads or external data.
"""
import json
import platform

import numpy as np
import sklearn
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, balanced_accuracy_score, confusion_matrix, f1_score,
    precision_score, recall_score, roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits


def benchmark():
    X, original_y = load_breast_cancer(return_X_y=True)
    y = (original_y == 0).astype(int)  # 1 = malignant; 0 = benign
    train, test = train_test_split(
        np.arange(len(y)), test_size=0.30, stratify=y, random_state=42
    )
    assert len(set(train) & set(test)) == 0
    assert len(train) + len(test) == 569 and X.shape[1] == 30
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    models = {
        "majority_prior": DummyClassifier(strategy="prior"),
        "logistic_regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, random_state=42)),
        "mlp_32_16": make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(32, 16), solver="lbfgs", alpha=0.1, max_iter=2000, random_state=42)),
    }
    scores = {}
    with threadpool_limits(limits=1):
        for name, model in models.items():
            auc = cross_val_score(model, X[train], y[train], cv=cv, scoring="roc_auc", error_score="raise")
            scores[name] = {"cv_roc_auc_mean": float(auc.mean()), "cv_roc_auc_std": float(auc.std()), "cv_roc_auc_folds": auc.tolist()}
        # Choose the candidate on development folds before accessing test labels.
        selected = max(scores, key=lambda name: scores[name]["cv_roc_auc_mean"])
        for name, model in models.items():
            model.fit(X[train], y[train])
            pred = model.predict(X[test])
            prob = model.predict_proba(X[test])[:, list(model.classes_).index(1)]
            tn, fp, fn, tp = confusion_matrix(y[test], pred, labels=[0, 1]).ravel()
            scores[name]["held_out"] = {
                "accuracy": accuracy_score(y[test], pred),
                "balanced_accuracy": balanced_accuracy_score(y[test], pred),
                "roc_auc": roc_auc_score(y[test], prob),
                "malignant_precision": precision_score(y[test], pred, zero_division=0),
                "malignant_recall": recall_score(y[test], pred),
                "malignant_f1": f1_score(y[test], pred, zero_division=0),
                "specificity": float(tn / (tn + fp)),
                "confusion_matrix": {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)},
            }
            assert tn + fp + fn + tp == len(test)
    return {
        "evidence_type": "new_independent_benchmark_not_historical_lstm",
        "dataset": "scikit-learn bundled Wisconsin Diagnostic Breast Cancer",
        "samples": len(y), "features": X.shape[1],
        "train_samples": len(train), "test_samples": len(test), "test_malignant": int(y[test].sum()),
        "split": "stratified 70/30, seed 42; 5-fold stratified CV on training only; fixed models; default decision thresholds",
        "versions": {"python": platform.python_version(), "numpy": np.__version__, "scikit_learn": sklearn.__version__},
        "selected_by_development_cv_roc_auc": selected, "models": scores,
        "limitations": "Single public dataset and split; no external validation or clinical applicability. Not directly comparable to historical unseeded LSTM split.",
    }


if __name__ == "__main__":
    print(json.dumps(benchmark(), indent=2, allow_nan=False))
