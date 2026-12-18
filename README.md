# Applied Machine Learning Lab

**Jessie Cortes | Artificial Intelligence certificate coursework portfolio**

[Artificial Intelligence Certificate](https://learn.utoronto.ca/programs-courses/certificates/artificial-intelligence) — University of Toronto, School of Continuing Studies (coursework undertaken in 2024).

Selected coursework assignments and capstone experiments across machine learning, deep learning, computer vision, NLP and intelligent agents. The portfolio highlights model development, model comparisons, evaluation and prototype implementation; guided practice notebooks are catalogued separately.

## Flagship certification projects

| Project | What I built | Recorded result / evidence |
| --- | --- | --- |
| **[Breast-cancer classification](coursework/deep-learning/breast-cancer-classification.md)** | Four-layer LSTM for Wisconsin Diagnostic Breast Cancer features; compared my baseline with two AI-assisted configurations | **96.49% accuracy**, **95.8% malignant recall**, **95.8% F1** (171 records; validation reused for evaluation) |
| **[Flower classification](coursework/deep-learning/flower-transfer-learning/)** | VGG16 transfer learning, frozen vs. fine-tuned backbone, dropout and learning-rate experiments | **87.36% reported test accuracy** vs. 82.61% baseline (+4.76 percentage points) |
| **[Hotel review intelligence](coursework/BENCHMARKS.md#hotel-review-intelligence-and-chatbot)** | Naive Bayes, BERT, RoBERTa, score prediction, topic modeling and LangChain chatbot | Random forest regression: **1.1873 reported test MAE**; sentiment scores excluded as generalization benchmarks because of data overlap |

## Additional selected coursework

| Project | What I built | Recorded result / evidence |
| --- | --- | --- |
| **[Convolutional variational autoencoder](coursework/deep-learning/variational-autoencoder/)** | Encoder/decoder trained on Shapes3D; two-dimensional latent space and visual reconstruction | **144,000 training images**, 30 epochs; saved reconstruction and KL losses |
| **[Probabilistic agents and Wumpus World](coursework/BENCHMARKS.md#wumpus-world-intelligent-agents)** | Grid-world simulation, agent actions, probabilistic belief states and experience collection | 4 × 4 world, 13 belief-state planes; saved sample simulation traces |
| **[Lecture assistant capstone](coursework/school-ai/lecture-assistant.md)** | Audio extraction, Whisper transcription and GPT-based question answering over a course corpus | Working prototype; retrieval reliability documented as a limitation |
| **[Neural-network regression](coursework/BENCHMARKS.md#neural-network-regression)** | Keras dense architectures and optimizer/activation comparisons | **34.51 test MSE** and **3.58 test MAE** from separate historical baseline fits |

**Evidence standard:** Figures above are recovered from saved coursework notebook outputs, not newly reproduced claims. Some experiments reused test data or have other limitations. See the [benchmark ledger](coursework/BENCHMARKS.md) for exact source cells and evaluation notes.

### New reproducible breast-cancer benchmark

A separate, independently run CPU baseline compares majority-class prediction, logistic regression and a small MLP using stratified 70/30 data splitting and five-fold cross-validation on training data only. Logistic regression selected by development CV achieved **97.08% held-out accuracy**, **0.9975 ROC-AUC**, and **93.75% malignant recall** on 171 records. This is a new benchmark, not the original LSTM score. See the [methods and results](coursework/deep-learning/breast-cancer-classification.md#independent-reproducible-baseline).

[Explore the complete certification coursework index](coursework/README.md) · [Benchmark ledger](coursework/BENCHMARKS.md) · [Reproducibility checks](evidence/)

## Run the coursework examples

The [certification coursework](coursework/README.md#run-the-examples) includes setup instructions and four standalone examples. The independent breast-cancer benchmark can be run using the dependency versions documented in its [case study](coursework/deep-learning/breast-cancer-classification.md#independent-reproducible-baseline).

## Supporting practice archive

[Browse the 17 earlier notebook collections](docs/PRACTICE_NOTEBOOKS.md). These are primarily foundational exercises and exploratory integrations in speech, NLP, vision and deployment, not flagship or original research claims. The accompanying 17/17 smoke-test passes show that the tested paths execute; they are not accuracy benchmarks.

[Provenance](manifest.json) · [Validation roadmap](docs/VALIDATION.md) · [Publication review](docs/PUBLICATION.md).
