# AI certification coursework

Selected work by Jessie Cortes from the Deep Learning and School AI coursework archive. These entries describe the student experiments, the implementation decisions, and what the available evidence supports.

## Deep Learning ? SCS 3546

| Project | Portfolio evidence |
| --- | --- |
| Keras regression | [Existing lab project](../projects/deep-learning/keras-regression/) |
| Flower classification with VGG16 | [Case study and selected model code](deep-learning/flower-transfer-learning/) |
| Lexical and semantic retrieval | [Comparison and runnable TF-IDF baseline](deep-learning/retrieval-comparison/) |
| Convolutional variational autoencoder | [Case study and architecture reconstruction](deep-learning/variational-autoencoder/) |
| Breast-cancer classification coursework | [Dataset and evaluation review](deep-learning/breast-cancer-classification.md) |

## School AI

| Project | Portfolio evidence |
| --- | --- |
| Nearest-neighbor estimation | [Runnable reconstruction of the NumPy exercise](school-ai/nearest-neighbor-estimation/) |
| Intelligent Agents lecture assistant | [Capstone architecture, contribution, and limitations](school-ai/lecture-assistant.md) |
| Review analysis | [Design sketch and implementation status](school-ai/review-analysis.md) |

The coursework notes distinguish historical experiments from new, small checks. The public material consists of portfolio summaries, selected implementation code, and newly written examples. The original course archive contains assignment sheets, private identifiers, lecture materials, and data files. Dataset and framework references are credited where used.

## Run the examples

Use Python 3.11 in a virtual environment. From the repository root, with that environment activated:

```sh
python -m pip install -r coursework/requirements.txt
python -m jupyterlab
```

Open a notebook under `coursework/`, select the Python 3 kernel from that environment, and run all cells. The examples use small local fixtures or construct models with randomly initialized weights. Installing packages requires network access. Running the notebooks requires no course data, credentials, model downloads, or GPU.

All four notebooks completed in fresh Jupyter kernels on Windows with Python 3.11.9, NumPy 1.26.4, scikit-learn 1.6.1, TensorFlow CPU 2.16.2, and Keras 3.16.0. The TensorFlow checks verify model construction and a synthetic forward pass.
