import numpy as np

def batch_generator(
    X,
    y,
    batch_size=32,
    shuffle=True
):
    """
    Generate mini-batches for deep learning training.
    """

    if len(X) != len(y):
        raise ValueError("X and y must have equal lengths.")

    if batch_size <= 0:
        raise ValueError("Batch size must be positive.")

    indices = np.arange(len(X))

    if shuffle:
        np.random.shuffle(indices)

    for start in range(0, len(X), batch_size):

        end = start + batch_size

        batch_indices = indices[start:end]

        yield X[batch_indices], y[batch_indices]


if __name__ == "__main__":

    X = np.random.rand(100, 5)
    y = np.random.randint(0, 2, size=100)

    for batch_number, (X_batch, y_batch) in enumerate(
        batch_generator(X, y, batch_size=20)
    ):

        print(f"Batch {batch_number + 1}")
        print("Input Shape:", X_batch.shape)
        print("Label Shape:", y_batch.shape)
