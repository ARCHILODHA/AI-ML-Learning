import numpy as np

def positional_encoding(sequence_length, embedding_dim):
    """
    Generate positional encodings using sine and cosine functions.
    """
    position = np.arange(sequence_length)[:, np.newaxis]
    dimensions = np.arange(embedding_dim)[np.newaxis, :]

    angles = position / np.power(
        10000,
        (2 * (dimensions // 2)) / embedding_dim
    )

    encoding = np.zeros((sequence_length, embedding_dim))

    encoding[:, 0::2] = np.sin(angles[:, 0::2])
    encoding[:, 1::2] = np.cos(angles[:, 1::2])

    return encoding


if __name__ == "__main__":
    encoding = positional_encoding(5, 8)

    print("Positional Encoding:")
    print(encoding)
