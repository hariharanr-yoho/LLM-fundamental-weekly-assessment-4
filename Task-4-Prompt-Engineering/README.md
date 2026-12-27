# Task 4 - Prompt Engineering Toolkit

## 1. Project Overview

The Prompt Engineering Toolkit demonstrates different prompt engineering techniques using Python.

The project evaluates customer support ticket classification, reasoning instructions, creative text generation, resume information extraction and structured JSON validation.

Due to OpenAI API credit limitations, this project was executed in LOCAL SIMULATION MODE.

All simulated results are clearly identified and are not actual LLM-generated benchmark results.

## 2. Objectives

- Understand system prompts and prompt engineering.
- Compare zero-shot and few-shot prompting.
- Evaluate ticket classification accuracy.
- Compare reasoning instructions.
- Understand temperature and top-p sampling.
- Extract structured information from resumes.
- Validate JSON outputs using Pydantic.
- Improve poorly written prompts.

## 3. Technologies Used

- Python
- JSON
- Pydantic
- PowerShell
- Visual Studio Code

## 4. Project Structure

```text
Task-4-Prompt-Engineering/
|
|-- data/
|   |-- golden_tickets.json
|   |-- resumes.json
|   |-- word_problems.json
|
|-- prompts/
|   |-- classification_v1.txt
|   |-- classification_v2.txt
|   |-- classification_v3.txt
|   |-- resume_plain.txt
|   |-- resume_json.txt
|   |-- creative_prompt.txt
|
|-- schemas/
|   |-- resume_schema.py
|
|-- results/
|   |-- classification_results.json
|   |-- reasoning_results.json
|   |-- creative_results.json
|   |-- resume_results.json
|   |-- summary.txt
|
|-- classification.py
|-- reasoning.py
|-- creative.py
|-- resume_extraction.py
|-- simulation.py
|-- main.py
|-- bad_prompts.txt
|-- requirements.txt
|-- README.md
```

## 5. Experiments Performed

### Experiment 1: Ticket Classification

Created a golden dataset containing 15 customer support tickets.

Categories:
- Billing
- Technical
- Account

Priority levels:
- Low
- Medium
- High

Three prompt versions were evaluated.

| Prompt | Correct | Accuracy |
|--------|---------|----------|
| V1 Basic | 9/15 | 60% |
| V2 Structured | 12/15 | 80% |
| V3 Few-shot | 14/15 | 93.33% |

### Experiment 2: Reasoning Instructions

Tested five mathematical word problems.

Compared:
- Plain prompting
- Prompt with step-by-step instructions

Both conditions were evaluated using the same five problems.

Note: Results were simulated and do not represent actual model reasoning performance.

### Experiment 3: Creative Prompting

Created a creative writing prompt about a robot discovering an abandoned library.

Test configurations:

| Temperature | Top-p | Runs |
|-------------|-------|------|
| 0 | 0.95 | 5 |
| 0.7 | 0.95 | 5 |
| 1.2 | 0.95 | 5 |
| 0.7 | 0.3 | 5 |
| 0.7 | 0.95 | 5 |

Total sample generations: 25.

Note: The simulation stores predefined stories. It does not implement actual temperature or top-p sampling.

### Experiment 4: Resume Information Extraction

Created five resume paragraphs.

Extracted:
- Name
- Skills
- Years of experience

Used Pydantic to validate the extracted JSON.

| Method | Invalid JSON |
|--------|--------------|
| Plain | 2/5 |
| JSON Mode | 0/5 |

Results are simulated.

### Experiment 5: Prompt Improvement

Created three deliberately bad prompts and rewrote them using clear instructions, constraints and output formats.

## 6. Pydantic Validation

Used a Pydantic model to validate resume information.

Expected fields:

- name: string
- skills: list of strings
- years_experience: integer

Extra fields are rejected and experience must be non-negative.

## 7. Installation

Install Python dependencies:

```bash
pip install -r requirements.txt
```

## 8. Execution

Run the complete project:

```bash
python main.py
```

## 9. Results

All experiment results are stored in the results folder.

Generated files:

- classification_results.json
- reasoning_results.json
- creative_results.json
- resume_results.json
- summary.txt

## 10. Concepts Learned

1. System prompts
2. Zero-shot prompting
3. Few-shot prompting
4. Role, Task, Constraints and Output Format
5. Reasoning instructions
6. Temperature and top-p
7. Structured output
8. JSON validation
9. Pydantic schemas
10. Prompt optimization

## 11. Conclusion

The Prompt Engineering Toolkit demonstrates how prompt structure, examples, constraints and output formats can be used to design and evaluate language-model workflows.

The project successfully executed all four experiment modules in local simulation mode.

The classification experiment demonstrated the evaluation of three prompt versions. Resume extraction demonstrated JSON parsing and Pydantic validation.

Because API credits were unavailable, the reported results are simulated demonstration results rather than actual OpenAI model measurements.

## 12. Project Status

Completed:
- Golden dataset creation
- Three classification prompts
- Reasoning experiment workflow
- Creative experiment workflow
- Resume extraction and validation
- Bad prompt improvement
- Result generation
- README documentation

**Execution Mode: LOCAL SIMULATION**
