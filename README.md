# Applied Machine Learning Lab

A curated portfolio of 17 early applied ML experiments by Jessie Cortes: neural networks, NLP, computer vision, speech and deployment. These are hands-on learning experiments, not claims of original model invention or production readiness.

**Status:** executable smoke demonstrations prepared; see [Notebook validation](https://github.com/Jcortes416/applied-machine-learning-lab/actions/workflows/notebook-validation.yml) for actual execution evidence. Publication review remains pending.

## Project catalog

### Deep learning

| Project | Focus |
| --- | --- |
| [Keras regression](projects/deep-learning/keras-regression/) | CSV inputs absent; validation/test separation needs review. |

### Natural language processing

| Project | Focus |
| --- | --- |
| [Conversational AI](projects/nlp/conversational-ai/) | Legacy BlenderBot conversation API; proposed compatibility environment. |
| [Sentence embeddings](projects/nlp/sentence-embeddings/) | MiniLM cosine similarity. |
| [Text summarization](projects/nlp/summarization/) | BART generation. |
| [Summarization and translation](projects/nlp/summarize-translate/) | BART and NLLB pipeline. |
| [Machine translation](projects/nlp/translation/) | NLLB multilingual generation. |

### Computer vision

| Project | Focus |
| --- | --- |
| [Image captioning](projects/vision/image-captioning/) | BLIP caption generation. |
| [Zero-shot image classification](projects/vision/zero-shot-classification/) | CLIP candidate-label ranking. |
| [Object detection](projects/vision/object-detection/) | DETR bounding boxes. |
| [Visual question answering](projects/vision/visual-question-answering/) | BLIP question answering. |
| [Image-text matching](projects/vision/image-text-retrieval/) | BLIP single-pair matching, not a retrieval benchmark. |

### Speech and audio

| Project | Focus |
| --- | --- |
| [Long-form speech recognition](projects/audio/whisper-long-form/) | Whisper timestamps, chunking and Gradio; local audio required. |
| [Speech recognition UI](projects/audio/whisper-gradio/) | Whisper microphone/upload UI. |
| [Speech transcription](projects/audio/whisper-transcription/) | Distil-Whisper inference. |
| [Text-to-speech](projects/audio/text-to-speech/) | Bark audio generation. |
| [Zero-shot audio classification](projects/audio/zero-shot-classification/) | CLAP audio scoring. |

### Deployment

| Project | Focus |
| --- | --- |
| [Hugging Face Spaces integration](projects/deployment/hugging-face-spaces/) | Gradio local UI and remote client; service availability unverified. |

## Reproduce

Choose a project and follow its README. Use independent Python environments. Dependencies are proposed and not locked; large models and datasets are not bundled.

Run `python scripts/validate_lab.py` for offline structure and syntax checks. Use `python scripts/run_notebook.py projects/<category>/<project>` to execute one notebook in its own environment. See [validation roadmap](docs/VALIDATION.md) for scope and evidence.

See [provenance](manifest.json), [validation roadmap](docs/VALIDATION.md), and [publication checklist](docs/PUBLICATION.md). Original repositories remain intact. This lab is private pending review.
