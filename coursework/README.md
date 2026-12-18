# University of Toronto Artificial Intelligence certificate coursework

Selected 2024 work by Jessie Cortes from the [Artificial Intelligence Certificate](https://learn.utoronto.ca/programs-courses/certificates/artificial-intelligence) — University of Toronto, School of Continuing Studies, including Deep Learning (SCS 3546), Machine Learning, and Intelligent Agents / School AI. The portfolio separates recorded coursework experiments, later reproducibility checks and unverified design sketches.

**[Benchmark ledger](BENCHMARKS.md)** — historical notebook outputs, methodology, limitations, and new independently measured results.

## Featured projects

| Project | Model / task | Evidence |
| --- | --- | --- |
| [Breast-cancer classification](deep-learning/breast-cancer-classification.md) | LSTM, binary classification | 96.49% recorded accuracy; new independent baseline with 97.08% held-out accuracy |
| [Flower classification](deep-learning/flower-transfer-learning/) | VGG16 transfer learning | 87.36% highest recorded test accuracy; reused test set for comparisons |
| [Hotel review intelligence and chatbot](BENCHMARKS.md#hotel-review-intelligence-and-chatbot) | Naive Bayes, BERT, RoBERTa, LangChain | Saved classifier and regression outputs; classifier evaluation leakage disclosed |
| [Neural-network regression](BENCHMARKS.md#neural-network-regression) | Dense Keras models | Historical MSE 34.51, MAE 3.58 (different baseline fits) |
| [Convolutional variational autoencoder](deep-learning/variational-autoencoder/) | Shapes3D, reconstruction, latent generation | 2D latent space, 144,000 training examples, 30 epochs |
| [Wumpus World](BENCHMARKS.md#wumpus-world-intelligent-agents) | Simulation and probabilistic agents | Agent traces and 13-plane belief-state representation |
| [Lecture assistant](school-ai/lecture-assistant.md) | Audio → transcription → question answering | Capstone architecture and contribution |

## Additional coursework

The [practice notebook archive](../docs/PRACTICE_NOTEBOOKS.md) is separate from these selected projects.

- [Lexical and semantic retrieval](deep-learning/retrieval-comparison/): TF-IDF, GloVe and BERT comparison and runnable lexical baseline.
- [Nearest-neighbor estimation](school-ai/nearest-neighbor-estimation/): NumPy implementation using L1/L2 distance and aggregation.
- [Review analysis design sketch](school-ai/review-analysis.md): modular preprocessing, classification and topic-analysis interfaces.

Raw archival coursework is not required to run the clean portfolio examples. Historical results have not been retrained in the current environment; original data, legacy dependencies, and credential-free settings may be needed. Do not use any credentials or private keys from an archive.

## Run the examples

Use Python 3.11 in a virtual environment. From the repository root, with that environment activated:

```sh
python -m pip install -r coursework/requirements.txt
python -m jupyterlab
```

Open a notebook under `coursework/`, select the Python 3 kernel from that environment, and run all cells. The examples use small local fixtures or construct models with randomly initialized weights. Installing packages requires network access. Running the notebooks requires no course data, credentials, model downloads, or GPU.

The four original standalone notebooks completed in fresh Jupyter kernels on Windows with Python 3.11.9, NumPy 1.26.4, scikit-learn 1.6.1, TensorFlow CPU 2.16.2, and Keras 3.16.0. The TensorFlow checks verify model construction and a synthetic forward pass.
