WEEK 4 – TASK 2
Capabilities and Limitations Lab
1. Objective

The objective of this task is to explore the capabilities and limitations of Large Language Models (LLMs) through practical experiments.

The experiments cover summarization, classification, information extraction, translation, code generation, hallucination, knowledge cutoff, context length and reasoning.

2. Technologies Used
Python
CSV
VS Code
ChatGPT
PowerShell
3. Experiments Performed

A total of 11 experiments were performed.

No.	Experiment	Purpose
1	Summarisation	Summarize customer support tickets
2	Classification	Categorize customer complaints
3	Extraction	Extract structured information
4	Translation	Translate English into Tamil
5	Code Generation	Generate Python code
6	Knowledge Cutoff	Test knowledge of recent events
7	Hallucination Without Safeguard	Observe unsupported information
8	Hallucination With Safeguard	Test uncertainty instructions
9	Context Length	Retrieve a fact from supplied text
10	Arithmetic Reasoning	Solve a mathematical problem
11	Logic Puzzle	Test logical reasoning
4. Result Recording

The actual LLM prompts, responses and ratings were recorded in:

results.csv

The CSV contains these columns:

Test
Prompt
Result
Rating

Each experiment was evaluated on a scale of 1 to 5.

5. Knowledge Cutoff Test

A recent-event question was used to examine whether the model could provide reliable information about events beyond its existing knowledge.

The test demonstrated the importance of verifying current information using reliable sources.

6. Hallucination Test

Two prompts were used with a fictional research paper.

Without safeguard: The model was tested for its tendency to produce unsupported information.

With safeguard: The instruction "If unsure, say I don't know" was added to encourage the model to acknowledge uncertainty.

7. Context Length Test

A company project code was placed in the middle of a text.

The model was asked to identify the code.

Expected answer: SKY7429.

8. Arithmetic and Logic Tests

Arithmetic calculations were manually verified.

Logic puzzle result:

Ravi is taller than Arun.
Arun is taller than Priya.
Therefore, Priya is the shortest.
9. Five Business Safeguards
Human Review: Important decisions and sensitive responses should be reviewed by a human.
Fact Verification: Verify important information using trusted databases and sources.
Input Validation: Validate user inputs and restrict inappropriate or unexpected data.
Privacy Protection: Do not expose confidential customer information, passwords or personal data.
Output Validation: Check generated answers for accuracy, relevance and harmful content before displaying them.
10. Conclusion

This task demonstrated that LLMs can perform useful language and reasoning tasks, but they can also produce inaccurate information, hallucinations and reasoning errors.

Business applications should use validation, human oversight and privacy safeguards to improve reliability.