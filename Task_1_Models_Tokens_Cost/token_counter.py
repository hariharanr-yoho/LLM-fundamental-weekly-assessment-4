import tiktoken
import json
encoding = tiktoken.get_encoding("cl100k_base")
texts = {
    "Sentence": "Large language models are transforming artificial intelligence.",

    "Paragraph": """
    Large Language Models are artificial intelligence systems
    trained using large amounts of text data. They can generate
    text, answer questions, summarize documents and write code.
    """,

    "Page": """
    Artificial intelligence is transforming modern technology.

    Large Language Models are trained on huge datasets.
    They use transformer architectures to understand text
    and generate meaningful responses.

    LLMs are used in customer support, education, healthcare,
    software development and content generation.

    However, LLMs also have limitations. They can generate
    incorrect information, show bias and misunderstand context.

    Prompt engineering helps improve the quality of responses.
    """,
    "JSON": json.dumps({
        "ticket_id": 101,
        "customer": "Arun",
        "issue": "Payment failed",
        "priority": "High",
        "status": "Open"
    }, indent=2),
    "Tamil": "செயற்கை நுண்ணறிவு தொழில்நுட்பம் உலகை மாற்றுகிறது."
}
def count_tokens():
    print("\nTOKEN COUNT RESULTS\n")
    results = []
    for name, text in texts.items():
        tokens = encoding.encode(text)
        word_count = len(text.split())
        token_count = len(tokens)
        words_per_token = (
            word_count / token_count
            if token_count > 0 else 0
        )
        fits_8k = token_count <= 8192
        fits_128k = token_count <= 131072
        result = {
            "Text": name,
            "Words": word_count,
            "Tokens": token_count,
            "Words_per_token": round(words_per_token, 3),
            "Fits_8K": fits_8k,
            "Fits_128K": fits_128k
        }
        results.append(result)
        print("Text:", name)
        print("Words:", word_count)
        print("Tokens:", token_count)
        print("Words per token:", round(words_per_token, 3))
        print("Fits 8K:", fits_8k)
        print("Fits 128K:", fits_128k)
        print("-" * 40)
    return results
if __name__ == "__main__":
    count_tokens()
