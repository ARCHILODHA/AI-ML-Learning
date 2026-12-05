import numpy as np

def apply_weight_decay(
    weights,
    learning_rate=0.01,
    weight_decay=0.001
):
    """
    Apply decoupled weight decay to model parameters.
    """

    updated_weights = weights * (
        1 - learning_rate * weight_decay
    )

    return updated_weights


if __name__ == "__main__":

    weights = np.array([0.8, 0.5, 0.3, 0.9])

    updated_weights = apply_weight_decay(
        weights,
        learning_rate=0.01,
        weight_decay=0.1
    )

    print("Original Weights:")
    print(weights)

    print("\nUpdated Weights:")
    print(updated_weights)
