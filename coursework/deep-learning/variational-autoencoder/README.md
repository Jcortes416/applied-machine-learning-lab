# Convolutional variational autoencoder

**SCS 3546 ? Deep Learning ? Jessie Cortes**

The coursework used a convolutional encoder and decoder to reconstruct 64 ? 64 images. It compressed images into a two-dimensional latent distribution and explored reconstruction and latent-space visualization. The training objective combined reconstruction loss and KL divergence.

[Architecture notebook](Architecture.ipynb) reconstructs the coursework's two-dimensional architecture and checks tensor dimensions with a synthetic input when TensorFlow is available. It does not train on the original data. Python syntax and notebook structure were checked. The TensorFlow forward pass and historical training results remain unverified in this edition.

The reference implementation for the general training pattern is Fran?ois Chollet's [Keras variational autoencoder example](https://keras.io/examples/generative/vae/).
