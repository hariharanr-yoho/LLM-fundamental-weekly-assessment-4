import numpy as np
import matplotlib.pyplot as plt
def positional_encoding(max_positions=10, d_model=8):
    positions = np.arange(max_positions)[:, np.newaxis]
    dimensions = np.arange(d_model)[np.newaxis, :]
    angles = positions / np.power(
        10000,
        (2 * (dimensions // 2)) / d_model
    )
    encoding = np.zeros((max_positions, d_model))
    encoding[:, 0::2] = np.sin(angles[:, 0::2])
    encoding[:, 1::2] = np.cos(angles[:, 1::2])
    print("\nPOSITIONAL ENCODING")
    print("\nEncoding Shape:", encoding.shape)
    print("\nPositional Encoding Matrix:")
    print(np.round(encoding, 4))
    plt.figure(figsize=(10, 5))
    plt.imshow(encoding, cmap="viridis", aspect="auto")
    plt.colorbar(label="Encoding Value")
    plt.xlabel("Embedding Dimensions")
    plt.ylabel("Token Positions")
    plt.title("Sinusoidal Positional Encoding (10 x 8)")
    plt.xticks(range(d_model))
    plt.yticks(range(max_positions))
    plt.tight_layout()
    plt.savefig("positional_encoding.png")
    plt.show()
    return encoding
if __name__ == "__main__":
    positional_encoding()
