import numpy as np

def numerical_gradient(function, parameters, epsilon=1e-5):
    """
    Calculate numerical gradients using finite differences.
    """

    gradients = np.zeros_like(parameters, dtype=float)

    for i in range(len(parameters)):

        original_value = parameters[i]

        parameters[i] = original_value + epsilon
        positive_value = function(parameters)

        parameters[i] = original_value - epsilon
        negative_value = function(parameters)

        gradients[i] = (
            positive_value - negative_value
        ) / (2 * epsilon)

        parameters[i] = original_value

    return gradients


def loss_function(weights):
    return np.sum(weights ** 2)


if __name__ == "__main__":
    weights = np.array([1.0, 2.0, 3.0])

    gradients = numerical_gradient(
        loss_function,
        weights
    )

    print("Parameters:", weights)
    print("Numerical Gradients:", gradients)

    print("Expected Gradients:", 2 * weights)
