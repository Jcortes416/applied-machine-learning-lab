# Convolutional variational autoencoder

**SCS 3546 ? Deep Learning ? Jessie Cortes**

The coursework used a convolutional encoder and decoder to reconstruct 64 ? 64 images. It compressed images into a two-dimensional latent distribution and explored reconstruction and latent-space visualization. The training objective combined reconstruction loss and KL divergence.

[Architecture notebook](Architecture.ipynb) reconstructs the coursework's two-dimensional architecture and checks tensor dimensions with a synthetic input when TensorFlow is available. A clean Python 3.11 kernel completed the forward pass with TensorFlow CPU 2.16.2. Two synthetic inputs produced latent tensors of shape `(2, 2)` and finite reconstructions of shape `(2, 64, 64, 3)`. Historical training results would require the original experiment setup.

The reference implementation for the general training pattern is Fran?ois Chollet's [Keras variational autoencoder example](https://keras.io/examples/generative/vae/).
