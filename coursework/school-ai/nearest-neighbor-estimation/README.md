# Nearest-neighbor estimation

**School AI ? Jessie Cortes**

The original NumPy exercise estimated a value from nearby observations and extended the idea to multivariate inputs using Manhattan and Euclidean distance. It also compared mean, median, and maximum aggregation.

[Estimation notebook](Estimation.ipynb) includes the structure of the original one-dimensional exercise and a cleaned-up multivariate variant. The latter applies the aggregation across neighboring rows and handles the edge case where every row is a neighbor. The examples use small arrays defined in the notebook. Assertions check both distance metrics, output shapes, and the boundary cases.
