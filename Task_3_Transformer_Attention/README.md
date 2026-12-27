WEEK 4 – TASK 3
Transformer Concepts in Code
Objective

To understand Transformer architecture through practical Python implementations of self-attention, multi-head attention and positional encoding.

Technologies Used
Python
NumPy
Matplotlib
Hugging Face Transformers
PyTorch
1. Single-Head Self-Attention

Implemented Query (Q), Key (K) and Value (V) matrices using NumPy.

Attention formula:

Attention(Q,K,V) = softmax(QKᵀ / √d) V

The program calculates a 4×4 attention matrix and verifies that every row sums to 1.0.

2. Multi-Head Attention

Implemented two attention heads. Their outputs are concatenated and passed through an output projection matrix.

3. Positional Encoding

Implemented sinusoidal positional encoding using sine and cosine functions.

Positions: 10
Dimensions: 8
Visualization: Matplotlib
Output: positional_encoding.png
4. Hugging Face Models

BERT: Used the encoder-only model bert-base-uncased for fill-mask prediction.

GPT-2: Used the decoder-only model gpt2 for text generation.

5. Encoder-only vs Decoder-only Models
Encoder-only models such as BERT understand context from both left and right directions.
They are useful for classification, text understanding and masked-word prediction.
Decoder-only models such as GPT-2 predict the next token using previous tokens.
They are useful for text generation and conversational applications.
Transformers allow parallel processing of tokens during training, unlike sequential RNN processing.
Self-attention helps transformers learn long-range relationships more effectively than traditional RNNs.
Conclusion

This task demonstrates self-attention, multi-head attention, positional encoding and the differences between encoder-only and decoder-only transformer models.