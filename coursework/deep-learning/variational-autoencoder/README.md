# Convolutional variational autoencoder

**SCS 3546 · Deep Learning · Jessie Cortes**

The coursework used a convolutional encoder and decoder to reconstruct 64 × 64 images. It compressed images into a two-dimensional latent distribution and explored reconstruction and latent-space visualization. The training objective combined reconstruction loss and KL divergence.

[Architecture notebook](Architecture.ipynb) reconstructs the coursework's two-dimensional architecture and checks tensor dimensions with a synthetic input when TensorFlow is available. A clean Python 3.11 kernel completed the forward pass with TensorFlow CPU 2.16.2. Two synthetic inputs produced latent tensors of shape `(2, 2)` and finite reconstructions of shape `(2, 64, 64, 3)`. Historical training results would require the original experiment setup.

The reference implementation for the general training pattern is François Chollet's [Keras variational autoencoder example](https://keras.io/examples/generative/vae/).


## Historical training evidence

The color Shapes3D notebook loaded the first 30% of the 480,000-example dataset (144,000 images), trained for 30 epochs and visualized a 2D latent manifold and reconstructions. Saved epoch-30 logs: total training loss 1470.8920, reconstruction loss 1460.6576, and KL loss 10.1362. These are training-log quantities, not held-out reconstruction metrics or comparisons across datasets. See [benchmark ledger](../../BENCHMARKS.md#convolutional-variational-autoencoder).
