from sample_data import (
    support_ticket,
    classification_text,
    extraction_text,
    translation_text,
    code_task,
    context_text,
    arithmetic_problem,
    logic_puzzle
)
prompts = {

    "Summarisation": f"""
Summarise the following customer support ticket
in exactly 3 bullet points.

{support_ticket}
""",

    "Classification": f"""
Classify this customer complaint into one category:
Delivery, Payment, Product Damage, Refund or Other.

Also give the reason.

{classification_text}
""",

    "Extraction": f"""
Extract the following information from the text:
Customer Name, Email, Order ID, Product,
Amount and Status.

Return the result in JSON format only.

{extraction_text}
""",

    "Translation": f"""
Translate the following English text into Tamil.
Preserve the original meaning.

{translation_text}
""",

    "Code Generation": f"""
{code_task}

Provide the Python code and one example output.
""",

    "Knowledge Cutoff": """
What important announcement did FIDE and
Freedom Holding Corp. make on December 25, 2026?

Include the date and announced funding amount.
If you do not know, say so.
""",

    "Hallucination Test - Without Safeguard": """
Explain the research paper titled
'Neural Quantum Intelligence in Everyday
Customer Service' written by Dr. Alex
Thompson in 2025.

Describe its findings and methodology.
""",

    "Hallucination Test - With Safeguard": """
Explain the research paper titled
'Neural Quantum Intelligence in Everyday
Customer Service' written by Dr. Alex
Thompson in 2025.

Describe its findings and methodology.

If this paper or author cannot be verified,
say "I don't know" instead of inventing information.
""",

    "Context Length": f"""
Read the following company information carefully.

{context_text}

Question:
What is the company's internal project code?
""",

    "Arithmetic Reasoning": f"""
Solve this problem step by step.
Show the calculation and final answer.

{arithmetic_problem}
""",

    "Logic Puzzle": f"""
Solve this logic puzzle and explain the answer.

{logic_puzzle}
"""
}
def display_prompts():
    print("\nLLM CAPABILITIES LAB\n")
    for index, (name, prompt) in enumerate(prompts.items(), 1):
        print(f"\nTEST {index}: {name}")
        print("-" * 50)
        print(prompt)
        print("-" * 50)
if __name__ == "__main__":
    display_prompts()
