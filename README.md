# Applied Machine Learning Lab

**Jessie Cortes | AI certification coursework and applied ML portfolio**

A collection of hands-on experiments in deep learning, machine learning, computer vision, natural language processing, intelligent agents and model deployment. The certification projects show the full workflow: preprocessing, model design, training, evaluation, comparison and prototype development.

## Featured AI certification projects

| Project | What I built | Recorded result / evidence |
| --- | --- | --- |
| **[Breast-cancer classification](coursework/deep-learning/breast-cancer-classification.md)** | Four-layer LSTM for Wisconsin Diagnostic Breast Cancer features; compared my baseline with two AI-assisted configurations | **96.49% accuracy**, **95.8% malignant recall**, **95.8% F1** (171 records; validation reused for evaluation) |
| **[Flower classification](coursework/deep-learning/flower-transfer-learning/)** | VGG16 transfer learning, frozen vs. fine-tuned backbone, dropout and learning-rate experiments | **87.36% reported test accuracy** vs. 82.61% baseline (+4.76 percentage points) |
| **[Hotel review intelligence](coursework/BENCHMARKS.md#hotel-review-intelligence-and-chatbot)** | Naive Bayes, BERT, RoBERTa, score prediction, topic modeling and LangChain chatbot | Saved classifier reports; **training/evaluation overlap invalidates their generalization scores** |
| **[Neural-network regression](coursework/BENCHMARKS.md#neural-network-regression)** | Keras dense architectures and optimizer/activation comparisons | **34.51 test MSE** and **3.58 test MAE** from separate historical baseline fits |
| **[Convolutional variational autoencoder](coursework/deep-learning/variational-autoencoder/)** | Encoder/decoder trained on Shapes3D; two-dimensional latent space and visual reconstruction | **144,000 training images**, 30 epochs; saved reconstruction and KL losses |
| **[Probabilistic agents and Wumpus World](coursework/BENCHMARKS.md#wumpus-world-intelligent-agents)** | Grid-world simulation, agent actions, probabilistic belief states and experience collection | 4 × 4 world, 13 belief-state planes; saved sample simulation traces |
| **[Lecture assistant capstone](coursework/school-ai/lecture-assistant.md)** | Audio extraction, Whisper transcription and GPT-based question answering over a course corpus | Working prototype; retrieval reliability documented as a limitation |

**Evidence standard:** Figures above are recovered from saved coursework notebook outputs, not newly reproduced claims. Some experiments reused test data or have other limitations. See the [benchmark ledger](coursework/BENCHMARKS.md) for exact source cells and evaluation notes.

### New reproducible breast-cancer benchmark

A separate, independently run CPU baseline compares majority-class prediction, logistic regression and a small MLP using stratified 70/30 data splitting and five-fold cross-validation on training data only. Logistic regression selected by development CV achieved **97.08% held-out accuracy**, **0.9975 ROC-AUC**, and **93.75% malignant recall** on 171 records. This is a new benchmark, not the original LSTM score. See the [methods and results](coursework/deep-learning/breast-cancer-classification.md#independent-reproducible-baseline).

[Explore the complete certification coursework index](coursework/README.md) · [Benchmark ledger](coursework/BENCHMARKS.md) · [Reproducibility checks](evidence/)

## Run the notebooks

The [certification coursework](coursework/README.md#run-the-examples) includes a Python 3.11 setup and four standalone examples. For the 17 earlier projects, each project page links to the runnable `SmokeTest.ipynb` and its dependencies. The earlier `Experiment.ipynb` notebooks preserve the learning experiments and may need older environments, local data or media, Colab, model downloads, or external services.

## Earlier notebook portfolio

| Project | Original notebook | Modern smoke test | Historical source |
| --- | --- | --- | --- |
| Keras regression | [Notebook](projects/deep-learning/keras-regression/Experiment.ipynb) | [Smoke test](projects/deep-learning/keras-regression/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Deep-Learning-Using-Keras/blob/0ab0973155dcf01fc03ea36d03feb9d261f2af67/Deep%20Learning%20Using%20Keras.ipynb) |
| Conversational AI | [Notebook](projects/nlp/conversational-ai/Experiment.ipynb) | [Smoke test](projects/nlp/conversational-ai/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Natural-Language-Processing-NLP-/blob/350c41b7d16016738509518c15a57ec26bb4229a/Natural%20Language%20Processing%20(NLP).ipynb) |
| Sentence embeddings | [Notebook](projects/nlp/sentence-embeddings/Experiment.ipynb) | [Smoke test](projects/nlp/sentence-embeddings/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Sentence-Embedding/blob/42b4d4c33414ad3662b049553e78774553f9d94a/Sentence%20Embedding.ipynb) |
| Text summarization | [Notebook](projects/nlp/summarization/Experiment.ipynb) | [Smoke test](projects/nlp/summarization/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Summarizer/blob/e294a4c4617053f0c20bc8bbb0beaed19c0e2942/Summerizer.ipynb) |
| Summarization and translation | [Notebook](projects/nlp/summarize-translate/Experiment.ipynb) | [Smoke test](projects/nlp/summarize-translate/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Summarizer-to-Translation-Combo/blob/0d3bd10a6988e4b9e311330884229d77d97380c4/Summerizer%20to%20Translation%20Combo.ipynb) |
| Machine translation | [Notebook](projects/nlp/translation/Experiment.ipynb) | [Smoke test](projects/nlp/translation/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Translator/blob/ebb7b0a4b8e3aa689de78959687f0081cc376b51/Translator.ipynb) |
| Image captioning | [Notebook](projects/vision/image-captioning/Experiment.ipynb) | [Smoke test](projects/vision/image-captioning/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Image-Caption/blob/67406e84f09c936955e89698064db0fe012166f7/Image%20Caption.ipynb) |
| Zero-shot image classification | [Notebook](projects/vision/zero-shot-classification/Experiment.ipynb) | [Smoke test](projects/vision/zero-shot-classification/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Image-Classification-Zero-Shot-/blob/a579f415aa320d30e4928655d40ff7c91b9336de/Image%20Classification%20(Zero%20Shot).ipynb) |
| Object detection | [Notebook](projects/vision/object-detection/Experiment.ipynb) | [Smoke test](projects/vision/object-detection/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Image-Object-Detection/blob/982ae4b1d7b1d9d3884afcb4f19958c9b4576d07/Image%20Object%20Detection.ipynb) |
| Visual question answering | [Notebook](projects/vision/visual-question-answering/Experiment.ipynb) | [Smoke test](projects/vision/visual-question-answering/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Image-QA/blob/902ca4f3bd1a1e1452a640304c6c0da0569fd205/Image%20QA.ipynb) |
| Image-text matching | [Notebook](projects/vision/image-text-retrieval/Experiment.ipynb) | [Smoke test](projects/vision/image-text-retrieval/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Image-Retrieval/blob/d848f0fa414981ed891df101e71efb33c662c75b/Image%20Retrival.ipynb) |
| Long-form speech recognition | [Notebook](projects/audio/whisper-long-form/Experiment.ipynb) | [Smoke test](projects/audio/whisper-long-form/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Auto-Speech-Recognition-Whisper-Speech-to-Long-Text-Demo/blob/a6ae6d2f21c40f9008ad74c2a935122168b961fb/Auto%20Speech%20Recognition%20LONG%20(Whisper%20Speech%20to%20Text)%20with%20DEMO.ipynb) |
| Speech recognition UI | [Notebook](projects/audio/whisper-gradio/Experiment.ipynb) | [Smoke test](projects/audio/whisper-gradio/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Auto-Speech-Recognition-Whisper-Speech-to-Text-with-DEMO/blob/1042d113006ad4dff4bf8018f8a6911e33af1da0/Auto%20Speech%20Recognition%20(Whisper%20Speech%20to%20Text)%20with%20DEMO.ipynb) |
| Speech transcription | [Notebook](projects/audio/whisper-transcription/Experiment.ipynb) | [Smoke test](projects/audio/whisper-transcription/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Auto-Speech-Recognition-with-Whisper/blob/1e89f3d18cf3ee6d1d513c42d8ff87955a9aa1ef/Auto%20Speech%20Recgnition%20(Whisper%20Speech%20to%20Text).ipynb) |
| Text-to-speech | [Notebook](projects/audio/text-to-speech/Experiment.ipynb) | [Smoke test](projects/audio/text-to-speech/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Text-to-Speech/blob/18de257299282fbfedd291d923ab3d49a97b6d87/Text%20to%20Speech.ipynb) |
| Zero-shot audio classification | [Notebook](projects/audio/zero-shot-classification/Experiment.ipynb) | [Smoke test](projects/audio/zero-shot-classification/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Zero-Shot-Audio-Classification/blob/c97400d1a46ec9c5fd3ca40e023d12297754dd10/Audio%20Classsification%20(Zero%20Shot).ipynb) |
| Hugging Face Spaces integration | [Notebook](projects/deployment/hugging-face-spaces/Experiment.ipynb) | [Smoke test](projects/deployment/hugging-face-spaces/SmokeTest.ipynb) | [Historical revision](https://github.com/Jcortes416/Hugging-Spaces-Deployment-API/blob/cb35c85665cfad6fde050e3f43ec9024c4ad2919/Hugging%20Spaces%20Deployment%20API.ipynb) |

## Evidence

All 17 earlier smoke notebooks passed the [recorded GitHub Actions run](https://github.com/Jcortes416/applied-machine-learning-lab/actions/runs/49892793053). [Execution evidence](evidence/) contains the executed notebooks, package versions, and results. These checks verify the tested inference and integration paths. Reproducing the historical experiments requires their original inputs and environments where documented.

[Provenance](manifest.json) · [Validation roadmap](docs/VALIDATION.md) · [Publication review](docs/PUBLICATION.md).
