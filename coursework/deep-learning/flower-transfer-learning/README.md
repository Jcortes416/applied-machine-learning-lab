# Flower classification with VGG16

**SCS 3546 · Deep Learning · Jessie Cortes**

The experiments classified flowers into five classes using a frozen ImageNet-pretrained VGG16 feature extractor and a Keras classifier. The original notebook loaded and resized images, split examples into training, validation, and test sets, and compared classifier width, dropout, optimizer choice, and learning rate. It records AI-assisted tuning suggestions as hypotheses investigated in the notebook.

[Model variants](ModelVariants.ipynb) preserves representative baseline, wider/dropout, and SGD/dropout configurations from the student's implementation. The builder defaults to random backbone weights to permit architecture inspection offline. The historical experiments used ImageNet weights. See the [VGG16 reference](https://www.tensorflow.org/api_docs/python/tf/keras/applications/VGG16) for input preprocessing.

A clean Python 3.11 kernel built all three models with TensorFlow CPU 2.16.2. Each has five outputs and a frozen backbone. The check measures architecture readiness. Full training requires the original dataset and setup; saved historical outputs are summarized below. A fair rerun would hold the image split and preprocessing fixed, fit each variant under the same budget, and report held-out metrics only after selecting the configuration on validation data.


## Saved historical evaluation

| Configuration | Reported test accuracy | Test cross-entropy |
| --- | ---: | ---: |
| Frozen VGG16, 256-unit classifier | 82.61% | 0.7135 |
| Frozen VGG16, 512 units + dropout, Adam 1e-4 | 83.15% | 0.5309 |
| Fine-tuned VGG16, Adam 1e-4 | 86.01% | 0.4162 |
| **Fine-tuned hybrid, Adam 7.5e-5** | **87.36%** | 0.4309 |

The highest observed accuracy improved on the initial baseline by 4.76 percentage points (rounded from unrounded notebook values). The notebook reports 2,347 training and 587 validation images and separate test images; the test set was evaluated repeatedly while experimenting. Accordingly, the best observed test score is exploratory rather than an untouched final estimate. The lower-loss fine-tuned model and the highest-accuracy hybrid are distinct.

See [benchmark ledger](../../BENCHMARKS.md#flower-classification) for source cell references. The offline ModelVariants notebook above is not a rerun of any training score.
