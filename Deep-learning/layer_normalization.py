import numpy as np

def layer_normalization(x, epsilon=1e-5):
    """
    Normalize input features for each individual sample.
    """

    mean = np.mean(x, axis=-1, keepdims=True)

    variance = np.var(x, axis=-1, keepdims=True)

    normalized = (x - mean) / np.sqrt(variance + epsilon)

    return normalized


if __name__ == "__main__":
    data = np.array([
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ], dtype=float)

    output = layer_normalization(data)

    print("Original Data:")
    print(data)

    print("\nNormalized Data:")
    print(output)
