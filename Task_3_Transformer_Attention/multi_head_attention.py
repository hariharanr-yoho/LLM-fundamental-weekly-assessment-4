import numpy as np
def softmax(x):
    x = x - np.max(x, axis=-1, keepdims=True)
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x, axis=-1, keepdims=True)
def multi_head_attention():
    np.random.seed(42)
    X = np.array([
        [1, 0, 1, 0],
        [0, 2, 0, 2],
        [1, 1, 1, 1],
        [2, 0, 2, 0]
    ], dtype=float)
    d_model = 4
    num_heads = 2
    head_dim = d_model // num_heads
    Wq = np.random.randn(d_model, d_model)
    Wk = np.random.randn(d_model, d_model)
    Wv = np.random.randn(d_model, d_model)
    Q = X @ Wq
    K = X @ Wk
    V = X @ Wv
    heads = []
    for h in range(num_heads):
        start = h * head_dim
        end = start + head_dim
        q = Q[:, start:end]
        k = K[:, start:end]
        v = V[:, start:end]
        scores = q @ k.T / np.sqrt(head_dim)
        weights = softmax(scores)
        head_output = weights @ v
        heads.append(head_output)
        print(f"\nHead {h + 1} Attention Weights:")
        print(np.round(weights, 4))
        print("Row sums:", weights.sum(axis=1))
    concatenated = np.concatenate(heads, axis=1)
    Wo = np.random.randn(d_model, d_model)
    final_output = concatenated @ Wo
    print("\nMULTI-HEAD ATTENTION")
    print("\nConcatenated Output:")
    print(np.round(concatenated, 4))
    print("\nFinal Output After Projection:")
    print(np.round(final_output, 4))
    print("\nNumber of Heads:", num_heads)
if __name__ == "__main__":
    multi_head_attention()
