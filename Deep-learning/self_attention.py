import numpy as np

def softmax(x):
    exp_values = np.exp(x - np.max(x, axis=-1, keepdims=True))
    return exp_values / np.sum(exp_values, axis=-1, keepdims=True)


def scaled_dot_product_attention(query, key, value):
    """
    Calculate scaled dot-product attention.
    """
    key_dimension = key.shape[-1]

    scores = np.matmul(query, key.T) / np.sqrt(key_dimension)

    attention_weights = softmax(scores)

    output = np.matmul(attention_weights, value)

    return output, attention_weights


if __name__ == "__main__":
    query = np.random.rand(3, 4)
    key = np.random.rand(3, 4)
    value = np.random.rand(3, 4)

    output, weights = scaled_dot_product_attention(
        query, key, value
    )

    print("Attention Output:")
    print(output)

    print("\nAttention Weights:")
    print(weights)
