from attention import self_attention
from multi_head_attention import multi_head_attention
from positional_encoding import positional_encoding
def main():
    print("=" * 55)
    print("WEEK 4 - TASK 3")
    print("TRANSFORMER CONCEPTS IN CODE")
    print("=" * 55)
    print("\nTASK 1: SINGLE-HEAD SELF-ATTENTION")
    self_attention()
    print("\nTASK 2: MULTI-HEAD ATTENTION")
    multi_head_attention()
    print("\nTASK 3: POSITIONAL ENCODING")
    positional_encoding()
    print("\nAll NumPy experiments completed!")
if __name__ == "__main__":
    main()
