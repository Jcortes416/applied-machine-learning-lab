# Flower classification with VGG16

**SCS 3546 ? Deep Learning ? Jessie Cortes**

The experiment classified flowers into five classes using a frozen ImageNet-pretrained VGG16 feature extractor and a Keras classifier. The original notebook loaded and resized images, split examples into training, validation, and test sets, and compared classifier width, dropout, optimizer choice, and learning rate. It records AI-assisted tuning suggestions as hypotheses investigated in the notebook.

[Model variants](ModelVariants.ipynb) preserves representative baseline, wider/dropout, and SGD/dropout configurations from the student's implementation. The builder defaults to random backbone weights to permit architecture inspection offline. The historical experiments used ImageNet weights. See the [VGG16 reference](https://www.tensorflow.org/api_docs/python/tf/keras/applications/VGG16) for input preprocessing.

A clean Python 3.11 kernel built all three models with TensorFlow CPU 2.16.2. Each has five outputs and a frozen backbone. The check measures architecture readiness. Full training and historical metrics require the original dataset and setup. A fair rerun would hold the image split and preprocessing fixed, fit each variant under the same budget, and report held-out metrics only after selecting the configuration on validation data.
