import numpy as np
def softmax(x):
    """Apply numerically stable row-wise softmax."""
    x = x - np.max(x, axis=-1, keepdims=True)
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x, axis=-1, keepdims=True)
def self_attention():
    X = np.array([
        [1, 0, 1, 0],
        [0, 2, 0, 2],
        [1, 1, 1, 1],
        [2, 0, 2, 0]
    ], dtype=float)
    Q = X.copy()
    K = X.copy()
    V = X.copy()
    d = Q.shape[1]
    scores = Q @ K.T / np.sqrt(d)
    attention_weights = softmax(scores)
    output = attention_weights @ V
    print("\nSINGLE HEAD SELF-ATTENTION")
    print("\nAttention Scores:")
    print(scores)
    print("\nAttention Weights (4x4):")
    print(np.round(attention_weights, 4))
    print("\nRow sums:")
    print(np.sum(attention_weights, axis=1))
    print("\nAttention Output:")
    print(np.round(output, 4))
    assert np.allclose(
        np.sum(attention_weights, axis=1),
        1.0
    )
    print("\nVerification: Every row sums to 1.0")
if __name__ == "__main__":
    self_attention()
