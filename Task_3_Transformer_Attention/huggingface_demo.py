from transformers import pipeline
def bert_demo():
    print("\nBERT FILL-MASK DEMO")
    fill_mask = pipeline(
        "fill-mask",
        model="bert-base-uncased"
    )
    sentence = "Artificial intelligence is a [MASK] technology."
    results = fill_mask(sentence)
    print("\nInput:", sentence)
    print("\nPredictions:")
    for result in results[:3]:
        print(
            result["token_str"],
            "Score:",
            round(result["score"], 4)
        )
def gpt2_demo():
    print("\nGPT-2 TEXT GENERATION")
    generator = pipeline(
        "text-generation",
        model="gpt2"
    )
    prompt = "Artificial intelligence can help people by"
    results = generator(
        prompt,
        max_new_tokens=30,
        do_sample=False,
        pad_token_id=generator.tokenizer.eos_token_id
    )
    print("\nInput:", prompt)
    print("\nGenerated Text:")
    print(results[0]["generated_text"])
if __name__ == "__main__":
    bert_demo()
    gpt2_demo()
