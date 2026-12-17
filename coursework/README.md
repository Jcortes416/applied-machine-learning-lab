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

Open the notebooks with a Python 3 Jupyter kernel and run cells from top to bottom. The nearest-neighbor example uses NumPy. The retrieval example uses NumPy and scikit-learn. The two architecture notebooks use TensorFlow and Keras.

The nearest-neighbor and TF-IDF examples were executed on their bundled synthetic fixtures. The TF-IDF check ranked the exact-match document first and produced equal zero scores on a related query without shared words. All four notebooks passed syntax checks. The original training datasets and historical metrics are outside the scope of these checks.
