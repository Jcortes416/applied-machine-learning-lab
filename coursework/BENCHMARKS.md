# Certification project benchmark ledger

Jessie Cortes · [Artificial Intelligence Certificate](https://learn.utoronto.ca/programs-courses/certificates/artificial-intelligence) — University of Toronto, School of Continuing Studies (coursework undertaken in 2024) · Recorded historical course experiments and subsequent independent checks

The numbers in this ledger are transcribed from actual saved code-cell outputs in the uploaded coursework, unless explicitly described as notebook narrative or a new run. Cell indices are zero-based positions in the archived notebook JSON (including Markdown cells). Scores are not equivalent across different tasks/datasets. Original notebooks are preserved in the archive; the portfolio does not redistribute raw credential material, course instructions or training data.

## Breast-cancer classification

[SCS 3546 final project case study](deep-learning/breast-cancer-classification.md) · [Saved original notebook](deep-learning/Final%20Assignment/Breast_Cancer_FNA_RNN%202.2.ipynb)

| Model | Reported evaluation accuracy | Precision (malignant) | Recall (malignant) | F1 (malignant) |
| --- | ---: | ---: | ---: | ---: |
| Student-designed 4-layer LSTM | 96.49% | 0.958 | 0.958 | 0.958 |
| Claude Opus-3-assisted variant | 95.32% | 0.957 | 0.930 | 0.943 |
| GPT-4-assisted variant | 95.32% | 0.944 | 0.944 | 0.944 |

- Dataset: Wisconsin Diagnostic Breast Cancer, 569 examples (357 benign, 212 malignant) and 30 features. Original split was 398 training / 171 evaluation records; label mapping M=1, B=0.
- Original source: final-assignment upload `aeb77800e30ae363ecd41d92102ae82f77554e2f`; cells 36/39, 45/47, 53/55 provide the reported evaluation scores. Cells 13–20 specify the dataset labels and split.
- Audit: the evaluation split was also used for validation and experimentation (cells 33, 42, 50); no seed or independent external test set was specified. The student-designed model's score is the strongest observed among these three configurations, not an independent clinical validation.
- New benchmark, separate from coursework: [script](deep-learning/breast-cancer-baseline.py) and [JSON results](deep-learning/breast-cancer-baseline-results.json). Fixed stratified split, train-fold preprocessing, five-fold model selection by ROC-AUC, then held-out evaluation. Logistic regression: 97.08% accuracy, ROC-AUC 0.9975, malignant F1 0.960, malignant recall 93.75%. Results were identical in two executions. No clinical claim.

## Flower classification

[Project case study and runnable architecture](deep-learning/flower-transfer-learning/)

| VGG16 configuration | Reported test accuracy | Test cross-entropy |
| --- | ---: | ---: |
| Frozen baseline (256-unit head) | 82.61% | 0.7135 |
| Frozen, 512-unit head, 0.5 dropout | 83.15% | 0.5309 |
| Unfrozen, Adam 1e-4 | 86.01% | 0.4162 |
| Unfrozen hybrid, Adam 7.5e-5 | **87.36%** | 0.4309 |

- Five flower classes, input shape 224 × 224 × 3. Recorded training/validation sizes: 2,347 / 587.
- Evidence: assignment 2 student submission, upload commit `ab971ed4da3fc7cada678c87aad5793e7bef9403`; cells 6, 12, 19, 94, 103. Cell 100 unfreezes the backbone, 101 sets the reduced learning rate, 102 trains the hybrid. The observed highest test score improves by 4.76 percentage points over the baseline.
- Limitations: the notebook repeatedly evaluated the test set and used image normalization rather than VGG16-specific preprocessing. Treat the results as exploratory experiments; repeat model selection on validation data and reserve an untouched test set.

## Hotel review intelligence and chatbot

Machine Learning final project: review preprocessing, sentiment estimation from rating-defined categories, Naive Bayes / BERT / RoBERTa classification, OpenAI embeddings with random forest score regression, topic modeling, and a LangChain CSV-agent chatbot.

| Experiment | Saved observed metric |
| --- | --- |
| Naive Bayes sentiment report | Accuracy 0.94; macro F1 0.92 |
| BERT sentiment report | Micro F1 0.99; macro F1 0.99 |
| RoBERTa sentiment report | Micro F1 0.98; macro F1 0.97 |
| Random forest score regression | MAE 1.1873; MSE 2.4584 (rating scale) |

**Leakage audit:** the sentiment code oversamples the complete 314-review frame (cell 41), splits those resampled rows into training and validation (cell 44), then uses the original frame as test data (cell 45). The numerical sentiment reports therefore describe an overlapping/in-sample evaluation, not generalization accuracy. They should not be used as a résumé performance claim. The random forest rating experiment has its own 80/20 split in cell 129; still verify independent reviews, duplicate handling, and embedding provenance before treating it as a benchmark.

Evidence: `Final_Proof_Of_Concept.ipynb` in Machine Learning / Final Project, upload commit `1c97053ee0892bd4d68c2675be60872b5bfb2c92`; classifier report outputs at cells 57, 76, 92 and regression output at cell 130. The companion `EuroHotelReviews_Chatbot_with_LangChain_ipynb.ipynb` includes executed sample questions and tool-driven CSV analysis (no systematic QA benchmark). The archival agent permits Python execution and needs sandboxing and scoped permissions before deployment; no original API token or key is needed for this portfolio summary.

## Neural-network regression

[Earlier Keras regression project](../projects/deep-learning/keras-regression/)

- Historical assignment 1 student submission, upload commit `1d098ee2c244dfdb27fee65e05b85d21b3e4d24c`: cell 19 reports baseline test MSE **34.51**; cell 23 reports baseline test MAE **3.58** from a separately trained MAE-loss model.
- Four 3-fold cross-validation models were compared. Saved calculated summary table (cell 69) gives:

| Dense configuration | Mean CV MAE | Fold SD |
| --- | ---: | ---: |
| 64/64 ReLU, Adam | 4.1741 | 0.9313 |
| 128/64 ReLU, Adam | 4.4372 | 0.6020 |
| 128/64 tanh, Adam | 3.8143 | 0.3270 |
| 128/64 tanh, RMSprop | **3.6014** | 0.2427 |

- Audit: several individual print statements reference different/stale variables and disagree with the computed table; a later chart uses explicitly hard-coded example data. The table is recorded as historical evidence, not a reconciled rerun. Original splits and fold-local preprocessing should be revalidated.
- Newer smoke test uses the diabetes dataset as a substitute; it recorded mean-only baseline test MSE 5314.44 and selected wide-network test MSE 4288.86. These are **different units and dataset**, not directly comparable to the older scores. [Executed notebook](../evidence/deep-learning/keras-regression/executed.ipynb).

## Convolutional variational autoencoder

[Architecture and case study](deep-learning/variational-autoencoder/).

Shapes3D color notebook in assignment 4 (upload commit `bdbec1d2ce5d6830c7fe82a2de59a9e4e4ba3f8e`): cell 3 loads 30% of 480,000 training images (144,000), cell 5 constructs the convolutional architecture with latent dimension 2, and cell 6 reports 30 epochs. Final training-log values: loss **1470.8920**, reconstruction loss **1460.6576**, KL loss **10.1362**. Cells 7–9 visualize generated manifolds and reconstructions. No independent held-out reconstruction score was recorded. The saved forward-pass check in the clean architecture example is distinct from training.

## Lexical and semantic retrieval

[Retrieval comparison](deep-learning/retrieval-comparison/) compares TF-IDF, GloVe soft-cosine and BERT-based cosine similarity over a 32-document exploratory corpus. The original assignment 3 submission (upload commit `862b2839391a77d115f11831c6b5c416b26ba`) saves ranked query results, e.g. cells 78 and 88. Similarity values are not retrieval accuracy; an independently judged query set and MRR/Recall@k are still needed.

## Wumpus World intelligent agents

Intelligent Agents archive (upload commit `65b10e772cb181b22b87410165137d7218a30533`). Student Wumpus simulation notebooks implement a grid environment, action updates, percepts, rewards, naïve action selection, and iteration across versions. The probabilistic agent notebooks encode beliefs in 13 feature planes over a 4 × 4 grid and collect state/action/reward experience.

- Recorded student simulation traces in the notebook titled `JessieCortes_Wumpusv0.10.ipynb` (e.g. cells 3, 5, 7, 9).
- The probabilistic-agent notebook narrative describes two 5,000-game experience sets and 152,926 moves, with one set reporting 39.8% wins. This is notebook narrative shared with the provided experience-collection scaffold, not an independently verified student win-rate benchmark. No executed aggregate result was found in the reviewed student probabilistic-agent notebook.
- Next experiment: compare seeded agent policies on identical generated worlds, recording success, mean reward, hazards and moves, with uncertainty across runs.

## Other capstones and verification

- [Lecture assistant](school-ai/lecture-assistant.md): audio extraction → Whisper transcription → corpus → conversational QA. Prototype described; no verified accuracy/citation benchmark yet.
- [Nearest-neighbor estimation](school-ai/nearest-neighbor-estimation/): executable small NumPy checks, not a production estimation benchmark.
- [Earlier smoke suite](../evidence/run-summary.json): 17/17 recorded checks passed. Smoke-test completion is evidence of executable integration, not a measure of model quality.

## Publication boundaries

Historical notebooks may contain proprietary assignment text, local paths, identifiers, credentials or licensed material. Keep potentially sensitive originals under controlled access, rotate any credentials exposed in version history, and complete the [publication review](../docs/PUBLICATION.md) before sharing raw archives. These summaries report numerical outputs and evaluation caveats without copying course assignment sheets or credential values.
