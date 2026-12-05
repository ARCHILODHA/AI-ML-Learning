import numpy as np

class MultiHeadAttention:

    def __init__(self, embedding_dim, num_heads):
        assert embedding_dim % num_heads == 0

        self.embedding_dim = embedding_dim
        self.num_heads = num_heads
        self.head_dim = embedding_dim // num_heads

        self.Wq = np.random.randn(embedding_dim, embedding_dim) * 0.1
        self.Wk = np.random.randn(embedding_dim, embedding_dim) * 0.1
        self.Wv = np.random.randn(embedding_dim, embedding_dim) * 0.1
        self.Wo = np.random.randn(embedding_dim, embedding_dim) * 0.1

    def softmax(self, x):
        exp_values = np.exp(x - np.max(x, axis=-1, keepdims=True))
        return exp_values / np.sum(exp_values, axis=-1, keepdims=True)

    def forward(self, x):
        batch_size, sequence_length, _ = x.shape

        Q = x @ self.Wq
        K = x @ self.Wk
        V = x @ self.Wv

        Q = Q.reshape(batch_size, sequence_length,
                      self.num_heads, self.head_dim)

        K = K.reshape(batch_size, sequence_length,
                      self.num_heads, self.head_dim)

        V = V.reshape(batch_size, sequence_length,
                      self.num_heads, self.head_dim)

        Q = Q.transpose(0, 2, 1, 3)
        K = K.transpose(0, 2, 1, 3)
        V = V.transpose(0, 2, 1, 3)

        scores = Q @ K.transpose(0, 1, 3, 2)
        scores = scores / np.sqrt(self.head_dim)

        weights = self.softmax(scores)

        attention = weights @ V

        attention = attention.transpose(0, 2, 1, 3)

        attention = attention.reshape(
            batch_size, sequence_length, self.embedding_dim
        )

        return attention @ self.Wo


if __name__ == "__main__":
    x = np.random.rand(1, 5, 8)

    model = MultiHeadAttention(
        embedding_dim=8,
        num_heads=2
    )

    output = model.forward(x)

    print("Multi-Head Attention Output:")
    print(output)
    print("Output Shape:", output.shape)
