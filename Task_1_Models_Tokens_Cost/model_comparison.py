models = [
    {
        "name": "GPT",
        "owner": "OpenAI",
        "weights": "Closed",
        "context": "Model dependent",
        "strengths": "Reasoning, coding, structured output"
    },
    {
        "name": "Claude",
        "owner": "Anthropic",
        "weights": "Closed",
        "context": "Model dependent",
        "strengths": "Writing, reasoning, coding"
    },
    {
        "name": "Llama",
        "owner": "Meta",
        "weights": "Open weights",
        "context": "Model dependent",
        "strengths": "Customization, self-hosting"
    },
    {
        "name": "Gemini",
        "owner": "Google",
        "weights": "Closed",
        "context": "Model dependent",
        "strengths": "Multimodal processing, long context"
    }
]
def display_models():
    print("\nLLM MODEL COMPARISON\n")
    for model in models:
        print("Model:", model["name"])
        print("Owner:", model["owner"])
        print("Weights:", model["weights"])
        print("Context:", model["context"])
        print("Strengths:", model["strengths"])
        print("-" * 45)


if __name__ == "__main__":
    display_models()
